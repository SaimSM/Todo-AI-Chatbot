from typing import List
from typing import Optional

from sqlmodel import select
from sqlmodel import Session

from backend.src.models.todo import TodoTask


class TodoService:
    """Manages CRUD operations for todo tasks in the database."""

    def __init__(self, session: Session):
        self.session = session

    def create_task(self, user_id: str, description: str) -> TodoTask:
        """Creates a new todo task for a specific user."""
        task = TodoTask(user_id=user_id, description=description)
        self.session.add(task)
        self.session.commit()
        self.session.refresh(task)
        return task

    def get_tasks(self, user_id: str) -> List[TodoTask]:
        """Retrieves all todo tasks for a specific user.

        Optimization hint: For large number of tasks, consider pagination
        or indexing `user_id` and `created_at` fields.
        """
        tasks = self.session.exec(
            select(TodoTask).where(TodoTask.user_id == user_id)
        ).all()
        return tasks

    def get_task_by_id(self, user_id: str, task_id: int) -> Optional[TodoTask]:
        """Retrieves a single todo task by its ID and user ID.

        Optimization hint: Ensure `id` and `user_id` are indexed for fast lookups.
        """
        task = self.session.exec(
            select(TodoTask).where(TodoTask.id == task_id, TodoTask.user_id == user_id)
        ).first()
        return task

    def update_task(
        self,
        user_id: str,
        task_id: int,
        description: Optional[str] = None,
        is_complete: Optional[bool] = None,
    ) -> Optional[TodoTask]:
        """Updates an existing todo task for a specific user."""
        task = self.get_task_by_id(user_id, task_id)
        if task:
            if description is not None:
                task.description = description
            if is_complete is not None:
                task.is_complete = is_complete
            self.session.add(task)
            self.session.commit()
            self.session.refresh(task)
        return task

    def delete_task(self, user_id: str, task_id: int) -> bool:
        """Deletes a todo task for a specific user."""
        task = self.get_task_by_id(user_id, task_id)
        if task:
            self.session.delete(task)
            self.session.commit()
            return True
        return False