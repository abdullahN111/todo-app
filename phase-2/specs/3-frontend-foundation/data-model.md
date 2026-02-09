# Data Model: Frontend Foundation (Next.js App Router)

## Entity: Task

**Fields** (as represented in frontend state):
- `id`: string | number (primary identifier, matches backend ID)
- `title`: string (required, min_length: 1, max_length: 200)
- `description`: string | null (optional, max_length: 1000)
- `isCompleted`: boolean (default: false)
- `userId`: string | number (foreign key reference to user, from backend API)
- `createdAt`: Date | string (timestamp from backend)
- `updatedAt`: Date | string (timestamp from backend, updated on change)

**Validation rules** (applied in frontend):
- Title must be 1-200 characters
- Description can be up to 1000 characters or null
- Task must belong to a valid user (verified by backend)

**State Management**:
- Local state representation for UI interactions
- Synchronized with backend API for persistent storage
- Optimistic updates for better UX during API operations

## Entity: API Client Response

**Structure** (for API responses):
- `data`: Task | Task[] (the actual task data)
- `status`: number (HTTP status code)
- `message`: string | null (optional message from API)
- `error`: boolean (indicates if response represents an error)

**Loading States**:
- `isLoading`: boolean (indicates ongoing request)
- `isSuccess`: boolean (indicates successful completion)
- `isError`: boolean (indicates error occurred)
- `error`: Error | null (error details if applicable)

## UI State Management

**Task State** (for frontend state management):
- `tasks`: Task[] (array of all tasks)
- `currentTask`: Task | null (currently selected task for editing)
- `isLoading`: boolean (indicates data loading)
- `error`: string | null (error message if applicable)

**Form State** (for task creation/editing forms):
- `formData`: Partial<Task> (current form data)
- `errors`: Record<string, string> (validation errors)
- `isSubmitting`: boolean (indicates form submission in progress)

## API Integration Patterns

**Request/Response Flow**:
1. UI Action triggers API request
2. Show loading state in UI
3. Send request to backend API
4. Handle response (success or error)
5. Update local state based on response
6. Hide loading state
7. Display appropriate feedback to user

**Error Handling**:
- Network errors: Display user-friendly message
- Validation errors: Highlight form fields and show specific messages
- Server errors: Log details and show generic message
- 404 errors: Handle gracefully (e.g., show "item not found" message)

**Loading States**:
- Global loading: Page-level loading indicator
- Local loading: Component-specific loading indicators
- Skeleton screens: Placeholder UI during initial load
- Optimistic updates: Immediate UI updates with rollback on error