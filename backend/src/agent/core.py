import json
from typing import Callable
from typing import Dict
from typing import List

from openai import OpenAI

from backend.src.config.settings import get_settings
from backend.src.mcp_tools.todo_tools import TodoMCPTools
from backend.src.models.message import Message

settings = get_settings()


class Agent:
    """Manages interaction with the OpenAI API for conversational task management.

    Orchestrates AI agent's logic, including tool invocation and message processing,
    to respond to user requests for managing todo tasks.
    """
    def __init__(self, session, user_id: str, messages: List[Message] = None):
        self.client = OpenAI(api_key=settings.OPENAI_API_KEY)
        self.user_id = user_id
        self.todo_tools = TodoMCPTools(session=session, user_id=user_id)
        self.available_tools: Dict[str, Callable] = {
            "add_task": self.todo_tools.add_task,
            "list_tasks": self.todo_tools.list_tasks,
            "update_task": self.todo_tools.update_task,
            "complete_task": self.todo_tools.complete_task,
            "delete_task": self.todo_tools.delete_task,
        }
        self.tools_schema: List[Dict] = [
            {
                "type": "function",
                "function": {
                    "name": "add_task",
                    "description": "Adds a new todo task for the current user.",
                    "parameters": {
                        "type": "object",
                        "properties": {
                            "description": {
                                "type": "string",
                                "description": "The description of the todo task.",
                            },
                        },
                        "required": ["description"],
                    },
                },
            },
            {
                "type": "function",
                "function": {
                    "name": "list_tasks",
                    "description": "Lists all todo tasks for the current user.",
                    "parameters": {
                        "type": "object",
                        "properties": {
                            "include_completed": {
                                "type": "boolean",
                                "description": (
                                    "Whether to include completed tasks."
                                ),
                            },
                        },
                    },
                },
            },
            {
                "type": "function",
                "function": {
                    "name": "update_task",
                    "description": "Updates an existing todo task for the current user.",
                    "parameters": {
                        "type": "object",
                        "properties": {
                            "task_id": {
                                "type": "integer",
                                "description": "The ID of the task to update.",
                            },
                            "description": {
                                "type": "string",
                                "description": "The new description of the task.",
                            },
                            "is_complete": {
                                "type": "boolean",
                                "description": (
                                    "The new completion status of the task."
                                ),
                            },
                        },
                        "required": ["task_id"],
                    },
                },
            },
            {
                "type": "function",
                "function": {
                    "name": "complete_task",
                    "description": (
                        "Marks a todo task as complete for the current user."
                    ),
                    "parameters": {
                        "type": "object",
                        "properties": {
                            "task_id": {
                                "type": "integer",
                                "description": "The ID of the task to complete.",
                            },
                        },
                        "required": ["task_id"],
                    },
                },
            },
            {
                "type": "function",
                "function": {
                    "name": "delete_task",
                    "description": "Deletes a todo task for the current user.",
                    "parameters": {
                        "type": "object",
                        "properties": {
                            "task_id": {
                                "type": "integer",
                                "description": "The ID of the task to delete.",
                            },
                        },
                        "required": ["task_id"],
                    },
                },
            },
        ]

        # Initialize messages with provided history
        self.messages = []
        if messages:
            for msg in messages:
                if msg["role"] == "user":
                    self.messages.append({"role": "user", "content": msg["content"]})
                elif msg["role"] == "assistant":
                    self.messages.append({"role": "assistant", "content": msg["content"]})

    def process_message(self, user_message: str) -> Dict:
        """Processes a user message using the AI agent, invoking tools as necessary.

        Args:
            user_message: The current message from the user.

        Returns:
            A dictionary with the assistant's response and invoked tools metadata.
        """
        # Add current user message only if it's not already part of the
        # loaded history. The frontend sends the entire conversation history,
        # so the user_message would already be part of the history, and we just
        # process that. This part of the logic needs refinement if only new
        # messages are sent from frontend. For now, we assume agent_messages
        # passed to init already includes the user's current message.

        response = self.client.chat.completions.create(
            model="gpt-4",  # Or another suitable model
            messages=self.messages,
            tools=self.tools_schema,
            tool_choice="auto",
        )

        response_message = response.choices[0].message
        tool_calls = response_message.tool_calls

        assistant_response_content = response_message.content
        invoked_tools_metadata = []

        if tool_calls:
            self.messages.append(response_message)

            for tool_call in tool_calls:
                function_name = tool_call.function.name
                try:
                    function_args = json.loads(tool_call.function.arguments)
                except json.JSONDecodeError:
                    tool_output = {
                        "status": "error",
                        "message": (
                            f"Invalid JSON arguments for tool '{function_name}'."
                        ),
                    }
                    assistant_response_content = (
                        "I encountered an error processing the tool's arguments. "
                        "Could you please rephrase your request?"
                    )
                    invoked_tools_metadata.append(
                        {
                            "tool_name": function_name,
                            "tool_arguments": tool_call.function.arguments,
                            # Keep raw for debugging
                            "tool_output": tool_output,
                        }
                    )
                    continue  # Skip to next tool call or final response

                if function_name in self.available_tools:
                    try:
                        function_to_call = self.available_tools[function_name]
                        tool_output = function_to_call(**function_args)

                        self.messages.append(
                            {
                                "tool_call_id": tool_call.id,
                                "role": "tool",
                                "name": function_name,
                                "content": json.dumps(tool_output),
                            }
                        )
                        invoked_tools_metadata.append(
                            {
                                "tool_name": function_name,
                                "tool_arguments": function_args,
                                "tool_output": tool_output,
                            }
                        )
                    except Exception as e:
                        tool_output = {
                            "status": "error",
                            "message": (
                                f"Error executing tool '{function_name}': {str(e)}"
                            ),
                        }
                        assistant_response_content = (
                            "I encountered an error while trying to perform that "
                            "action. Please try again or rephrase your request."
                        )
                        invoked_tools_metadata.append(
                            {
                                "tool_name": function_name,
                                "tool_arguments": function_args,
                                "tool_output": tool_output,
                            }
                        )
                else:
                    tool_output = {
                        "status": "error",
                        "message": f"Tool '{function_name}' not found.",
                    }
                    assistant_response_content = (
                        f"I'm sorry, I don't know how to use the tool "
                        f"'{function_name}'."
                    )
                    invoked_tools_metadata.append(
                        {
                            "tool_name": function_name,
                            "tool_arguments": function_args,
                            "tool_output": tool_output,
                        }
                    )

            second_response = self.client.chat.completions.create(
                model="gpt-4",
                messages=self.messages,
            )
            assistant_response_content = second_response.choices[0].message.content

        # Only append assistant message if there's actual content to avoid
        # duplicate entries when tool calls are made
        if assistant_response_content:
            self.messages.append(
                {"role": "assistant", "content": assistant_response_content}
            )

        return {
            "response": assistant_response_content,
            "invoked_tools": invoked_tools_metadata,
        }
