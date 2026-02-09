# Todo App Frontend with Auth-Aware API Client

A modern todo application built with Next.js 16+ using the App Router, featuring secure authentication and user-isolated task management.

## Features

- **JWT-Based Authentication**: Secure authentication with automatic token management
- **User-Isolated Task Access**: Users can only access their own tasks
- **Global 401 Handling**: Automatic logout and redirect when session expires
- **Secure Token Storage**: Proper storage and validation of JWT tokens
- **Protected Routes**: Components to protect routes that require authentication
- **Session Expiration UX**: Clear feedback and smooth transition when session expires
- Task management (create, read, update, delete)
- Task completion tracking
- Responsive UI with Tailwind CSS
- Client-side state management
- API integration with error handling
- Loading and error state management

## Tech Stack

- Next.js 16+ (App Router)
- React 18+
- TypeScript
- Tailwind CSS
- ESLint and Prettier

## Getting Started

### Prerequisites

- Node.js 18+
- npm or yarn

### Installation

1. Clone the repository
2. Install dependencies:

```bash
npm install
```

3. Create a `.env.local` file based on `.env.example`:

```bash
cp .env.example .env.local
```

4. Start the development server:

```bash
npm run dev
```

The application will be available at `http://localhost:3000`.

### Environment Variables

- `NEXT_PUBLIC_API_BASE_URL`: Base URL for the backend API (default: `http://localhost:8000`)

## Project Structure

```
frontend/
├── public/                 # Static assets
├── src/
│   ├── app/               # Next.js App Router pages
│   │   ├── layout.tsx     # Global layout
│   │   ├── page.tsx       # Home page
│   │   └── todos/         # Todos section
│   ├── components/        # React components
│   │   ├── ui/           # Reusable UI components
│   │   └── Task/         # Task-specific components
│   ├── hooks/             # Custom React hooks
│   ├── lib/               # Utilities and shared logic
│   └── services/          # Business logic and API services
├── package.json
├── next.config.js
├── tsconfig.json
└── tailwind.config.js
```

## Scripts

- `npm run dev` - Start development server
- `npm run build` - Build for production
- `npm run start` - Start production server
- `npm run lint` - Run ESLint
- `npm run test` - Run tests

## API Integration

The application communicates with the backend API through the auth-aware API client in `src/lib/auth/api-client.ts`. The API endpoints follow this pattern:

- GET `/api/{user_id}/tasks` - Get all tasks for a user
- POST `/api/{user_id}/tasks` - Create a new task
- GET `/api/{user_id}/tasks/{task_id}` - Get a specific task
- PUT `/api/{user_id}/tasks/{task_id}` - Update a task
- DELETE `/api/{user_id}/tasks/{task_id}` - Delete a task
- PATCH `/api/{user_id}/tasks/{task_id}/complete` - Update task completion status

### Auth-Aware API Client Features

The auth-aware API client provides:

- **Automatic JWT Token Injection**: All API requests automatically include the authenticated user's JWT token in headers
- **Global 401 Response Handling**: Unauthorized responses trigger automatic logout and redirect to login
- **User-Scoped Task Access**: All task operations are validated to ensure users can only access their own data
- **Secure Token Storage**: Proper storage and validation of JWT tokens with httpOnly cookie fallback
- **Session Expiration Handling**: Proactive token refresh and reactive logout when tokens expire

### Authentication Components

- `AuthProvider` (in `src/lib/auth/auth-provider.tsx`): Context provider that manages authentication state
- `useAuth` (in `src/lib/hooks/use-auth.ts`): Hook to access authentication state throughout the app
- `ProtectedRoute` (in `src/components/auth/protected-route.tsx`): Component to protect routes that require authentication
- `AuthGuard` (in `src/components/auth/auth-guard.tsx`): Component for guarding components based on authentication state
- `TokenManager` (in `src/lib/auth/token-manager.ts`): Secure token storage and validation
- `AuthUtils` (in `src/lib/utils/auth-utils.ts`): Utility functions for authentication-related operations
- `TaskService` (in `src/services/tasks/task-service.ts`): Service layer that enforces user-scoped task access

## Testing

To run tests:

```bash
npm run test
```

Tests are located in the `tests/` directory and use Jest and React Testing Library.

## Deployment

The application is configured for deployment on platforms like Vercel, Netlify, or traditional servers that support Next.js applications.

For more information, see the [Next.js deployment documentation](https://nextjs.org/docs/deployment).