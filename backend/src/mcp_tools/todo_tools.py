from typing import List
from typing import Optional

from sqlmodel import Session

from backend.src.services.todo_service import TodoService


class TodoMCPTools:
    """Provides a set of tools for the AI agent to interact with user's todo tasks.

    These tools encapsulate the business logic for managing todos.
    """

    def __init__(self, session: Session, user_id: str):
        self.todo_service = TodoService(session)
        self.user_id = user_id

    def add_task(self, description: str) -> dict:
        """Adds a new todo task for the current user."""
        task = self.todo_service.create_task(
            user_id=self.user_id, description=description
        )
        return {
            "status": "success",
            "message": f"Task '{task.description}' added with ID {task.id}.",
        }

    def list_tasks(self, include_completed: bool = False) -> List[dict]:
        """Lists all todo tasks for the current user."""
        tasks = self.todo_service.get_tasks(user_id=self.user_id)
        if not include_completed:
            tasks = [task for task in tasks if not task.is_complete]

        return [
            {
                "id": task.id,
                "description": task.description,
                "is_complete": task.is_complete,
            }
            for task in tasks
        ]

    def update_task(
        self,
        task_id: int,
        description: Optional[str] = None,
        is_complete: Optional[bool] = None,
    ) -> dict:
        """Updates an existing todo task for the current user."""
        task = self.todo_service.update_task(
            user_id=self.user_id,
            task_id=task_id,
            description=description,
            is_complete=is_complete,
        )
        if task:
            return {"status": "success", "message": f"Task ID {task_id} updated."}
        return {"status": "error", "message": f"Task ID {task_id} not found."}

    def complete_task(self, task_id: int) -> dict:
        """Marks a todo task as complete for the current user."""
        task = self.todo_service.update_task(
            user_id=self.user_id, task_id=task_id, is_complete=True
        )
        if task:
            return {
                "status": "success",
                "message": f"Task ID {task_id} marked as complete.",
            }
        return {"status": "error", "message": f"Task ID {task_id} not found."}

    def delete_task(self, task_id: int) -> dict:
        """Deletes a todo task for the current user."""
        success = self.todo_service.delete_task(user_id=self.user_id, task_id=task_id)
        if success:
            return {"status": "success", "message": f"Task ID {task_id} deleted."}
        return {"status": "error", "message": f"Task ID {task_id} not found."}
