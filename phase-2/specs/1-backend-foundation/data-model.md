# Data Model: Backend Foundation (FastAPI + SQLModel + Neon)

## Entity: User

**Fields**:
- `id`: UUID (primary key, default: generated)
- `username`: String (unique, indexed, max_length: 50)
- `email`: String (unique, indexed, max_length: 100)
- `created_at`: DateTime (default: current timestamp)
- `updated_at`: DateTime (default: current timestamp, updated on change)

**Relationships**:
- `tasks`: One-to-many relationship with Task entity (back_populates: "owner")

**Validation rules**:
- Username must be 3-50 characters alphanumeric with underscores/hyphens
- Email must follow standard email format
- Both username and email must be unique across all users

## Entity: Task

**Fields**:
- `id`: UUID (primary key, default: generated)
- `title`: String (required, max_length: 200)
- `description`: String (optional, max_length: 1000)
- `is_completed`: Boolean (default: False)
- `user_id`: UUID (foreign key to User.id, required)
- `created_at`: DateTime (default: current timestamp)
- `updated_at`: DateTime (default: current timestamp, updated on change)

**Relationships**:
- `owner`: Many-to-one relationship with User entity (back_populates: "tasks")

**Validation rules**:
- Title must be 1-200 characters
- Description can be up to 1000 characters or null
- Task must belong to a valid user
- User can only access their own tasks (enforced at API level)

## State Transitions

**Task State Transitions**:
- `created` → `in-progress` → `completed` (via update operations)
- `completed` → `in-progress` (to reopen task)

## Data Integrity Constraints

- Foreign key constraint: Task.user_id references User.id
- Unique constraints: User.username, User.email
- Indexes on frequently queried fields: User.id, User.username, Task.user_id, Task.is_completed
- Cascade delete: Tasks deleted when owning User is deleted