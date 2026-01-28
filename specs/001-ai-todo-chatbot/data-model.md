# Data Model: AI-Powered Todo Chatbot

This document defines the data models for the entities involved in the AI-Powered Todo Chatbot feature.

## User

Represents a user of the system.

-   **user_id**: `string` (Primary Key) - Unique identifier for the user.
-   **username**: `string` - The user's chosen username.
-   **hashed_password**: `string` - The user's hashed password.

## TodoTask

Represents a single task in a user's todo list.

-   **task_id**: `integer` (Primary Key) - Unique identifier for the task.
-   **user_id**: `string` (Foreign Key to User) - The user who owns the task.
-   **description**: `string` - The content of the task.
-   **is_complete**: `boolean` - The completion status of the task.
-   **created_at**: `datetime` - Timestamp of when the task was created.

## Conversation

Represents a single conversation thread between a user and the chatbot.

-   **conversation_id**: `string` (Primary Key) - Unique identifier for the conversation.
-   **user_id**: `string` (Foreign Key to User) - The user who owns the conversation.
-   **created_at**: `datetime` - Timestamp of when the conversation was started.

## Message

Represents a single message within a conversation.

-   **message_id**: `integer` (Primary Key) - Unique identifier for the message.
-   **conversation_id**: `string` (Foreign Key to Conversation) - The conversation this message belongs to.
-   **sender**: `string` (`user` or `assistant`) - Who sent the message.
-   **content**: `string` - The text of the message.
-   **created_at**: `datetime` - Timestamp of when the message was sent.
