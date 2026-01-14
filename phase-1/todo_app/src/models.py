"""
Todo data models for the console application.
"""
import uuid
from typing import Dict, List, Optional


class Todo:
    """
    Represents a single todo item with properties as defined in the data model.
    """

    def __init__(self, title: str, description: Optional[str] = None, completed: bool = False, todo_id: Optional[str] = None):
        """
        Initialize a Todo item.

        Args:
            title: The title of the todo item (required, 1-200 characters)
            description: Optional description (max 1000 characters)
            completed: Whether the todo is completed (default: False)
            todo_id: Optional ID (will be generated if not provided)
        """
        # Validate title
        if not title or not title.strip():
            raise ValueError("Title cannot be empty or consist only of whitespace")
        if len(title) > 200:
            raise ValueError(f"Title exceeds maximum length of 200 characters: {len(title)} provided")

        # Validate description if provided
        if description and len(description) > 1000:
            raise ValueError(f"Description exceeds maximum length of 1000 characters: {len(description)} provided")

        # Assign or generate ID
        self.id = todo_id if todo_id else str(uuid.uuid4())
        self.title = title
        self.description = description
        self.completed = completed

    def to_dict(self) -> Dict:
        """
        Convert the Todo object to a dictionary representation.

        Returns:
            Dictionary representation of the Todo object
        """
        return {
            "id": self.id,
            "title": self.title,
            "description": self.description,
            "completed": self.completed
        }

    @classmethod
    def from_dict(cls, data: Dict) -> 'Todo':
        """
        Create a Todo object from a dictionary representation.

        Args:
            data: Dictionary containing todo data

        Returns:
            Todo object
        """
        return cls(
            title=data["title"],
            description=data.get("description"),
            completed=data.get("completed", False),
            todo_id=data["id"]
        )

    def __repr__(self) -> str:
        """
        String representation of the Todo object.

        Returns:
            String representation
        """
        status = "✓" if self.completed else "○"
        desc = f" - {self.description}" if self.description else ""
        return f"[{status}] {self.title}{desc} (ID: {self.id})"