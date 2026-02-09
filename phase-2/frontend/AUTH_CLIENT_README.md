# Auth-Aware API Client

This document describes the implementation of the auth-aware API client that handles JWT-based authentication for the frontend application.

## Overview

The auth-aware API client provides:

- Automatic JWT token injection into API requests
- Global 401 response handling
- User-scoped task access
- Session expiration handling
- Secure token storage

## Components

### Authentication Context

The `AuthProvider` manages authentication state and provides authentication functions to the rest of the application.

### Token Management

The `TokenManager` handles secure storage and validation of JWT tokens using a combination of localStorage and cookies.

### API Client

The `apiClient` is a centralized wrapper that:
- Injects JWT tokens into request headers
- Handles 401 responses globally
- Implements token refresh logic

### Task Service

The `TaskService` ensures all task operations are scoped to the authenticated user and prevents cross-user data access.

## Usage

### Providing Authentication Context

Wrap your application with the `AuthProvider`:

```jsx
import { AuthProvider } from './lib/auth/auth-provider';

function App({ children }) {
  return (
    <AuthProvider>
      {children}
    </AuthProvider>
  );
}
```

### Using Authentication Hook

Access authentication state in your components:

```jsx
import { useAuth } from './lib/hooks/use-auth';

function MyComponent() {
  const { user, isAuthenticated, login, logout } = useAuth();

  if (!isAuthenticated) {
    return <div>Please log in</div>;
  }

  return <div>Welcome, {user.name}!</div>;
}
```

### Protected Routes

Protect routes using the `ProtectedRoute` component:

```jsx
import { ProtectedRoute } from './components/auth/protected-route';

function ProtectedPage() {
  return (
    <ProtectedRoute>
      <div>This content is only accessible when authenticated</div>
    </ProtectedRoute>
  );
}
```

## Security Features

- JWT tokens are validated before each request
- 401 responses trigger automatic logout and redirect
- All task operations are scoped to the authenticated user
- Secure token storage with httpOnly cookies where possible
- Proactive token refresh before expiration