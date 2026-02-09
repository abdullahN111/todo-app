# Data Model: Enforcing User Isolation

## Current Task Model
The existing task model needs to be updated to include user ownership information.

## Updated Task Model
```python
from sqlmodel import SQLModel, Field, Column, Integer, String, Boolean, DateTime
from datetime import datetime
import uuid

class TaskBase(SQLModel):
    title: str = Field(nullable=False)
    description: str = Field(default="")
    completed: bool = Field(default=False)
    user_id: uuid.UUID = Field(
        nullable=False,
        description="ID of the user who owns this task"
    )
    created_at: datetime = Field(default=datetime.utcnow())
    updated_at: datetime = Field(default=datetime.utcnow())

class Task(TaskBase, table=True):
    __tablename__ = "tasks"

    id: uuid.UUID = Field(
        default_factory=uuid.uuid4,
        primary_key=True,
        nullable=False
    )

class TaskCreate(TaskBase):
    pass

class TaskUpdate(SQLModel):
    title: str | None = None
    description: str | None = None
    completed: bool | None = None

class TaskResponse(TaskBase):
    id: uuid.UUID
    created_at: datetime
    updated_at: datetime
```

## Key Changes
1. **Added `user_id` field**: UUID field that represents the owner of the task
2. **Updated indexes**: Ensure proper indexing on `user_id` for efficient filtering
3. **Maintained existing fields**: All existing task properties remain unchanged

## Database Migration Strategy
1. Add `user_id` column to existing tasks table
2. Populate existing records with appropriate user_id values (if possible) or handle legacy data
3. Add NOT NULL constraint after populating existing records
4. Create index on `user_id` column for performance

## Query Patterns
With the updated model, all queries will follow this pattern:
```python
# Retrieve user's tasks
user_tasks = session.exec(
    select(Task).where(Task.user_id == authenticated_user_id)
).all()

# Check ownership before operations
task = session.exec(
    select(Task).where(
        Task.id == task_id,
        Task.user_id == authenticated_user_id
    )
).first()
```

## Security Implications
- All queries must filter by `user_id` to prevent cross-user access
- Direct database access without user filtering becomes a security vulnerability
- Proper indexing ensures performance isn't significantly impacted by additional WHERE clause