# Quickstart Guide: Better Auth Integration (Frontend)

## Prerequisites
- Node.js 18+ installed
- Next.js 14+ project with App Router
- Better Auth server configured (separate backend setup)

## Installation Steps

1. Install Better Auth client dependencies:
```bash
npm install better-auth @better-auth/react
```

2. The auth provider wrapper is located in `frontend/src/components/auth/AuthProvider.tsx`:
```tsx
'use client';

import { AuthProvider as BetterAuthProvider } from "@better-auth/react";

export function AuthProvider({ children }: { children: React.ReactNode }) {
  return (
    <BetterAuthProvider>
      {children}
    </BetterAuthProvider>
  );
}
```

3. The Next.js application is wrapped with the AuthProvider in `frontend/src/app/layout.tsx`:
```tsx
import './globals.css';
import type { Metadata } from 'next';
import { Inter } from 'next/font/google';
import { AuthProvider } from '@/components/auth/AuthProvider';

const inter = Inter({ subsets: ['latin'] });

export const metadata: Metadata = {
  title: 'Todo App',
  description: 'A simple todo application built with Next.js',
};

export default function RootLayout({
  children,
}: {
  children: React.ReactNode;
}) {
  return (
    <html lang="en">
      <body className={inter.className}>
        <AuthProvider>
          {children}
        </AuthProvider>
      </body>
    </html>
  );
}
```

4. Configure environment variables in `.env.local`:
```env
NEXT_PUBLIC_BETTER_AUTH_URL=http://localhost:8080/api/auth
NEXT_PUBLIC_BETTER_AUTH_COOKIE_NAME=auth_token
```

## Usage Examples

### Accessing Authentication State
```tsx
"use client";
import { useAuth } from "@/hooks/useAuth";

export default function Dashboard() {
  const { user, isAuthenticated, logout } = useAuth();

  if (!isAuthenticated) {
    return <div>Please log in</div>;
  }

  return (
    <div>
      <h1>Welcome, {user?.name}</h1>
      <button onClick={logout}>Logout</button>
    </div>
  );
}
```

### Creating Signup Form
```tsx
"use client";
import { useState } from "react";
import { useAuth } from "@/hooks/useAuth";

export default function SignupForm() {
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [name, setName] = useState("");
  const [error, setError] = useState("");
  const { signup } = useAuth();

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    try {
      const result = await signup(email, password, name);
      if (result?.error) {
        setError(result.error);
      }
    } catch (err: any) {
      setError(err.message || "Signup failed. Please try again.");
    }
  };

  return (
    <form onSubmit={handleSubmit}>
      {error && <div>{error}</div>}
      <input
        type="text"
        value={name}
        onChange={(e) => setName(e.target.value)}
        placeholder="Full Name"
      />
      <input
        type="email"
        value={email}
        onChange={(e) => setEmail(e.target.value)}
        placeholder="Email"
      />
      <input
        type="password"
        value={password}
        onChange={(e) => setPassword(e.target.value)}
        placeholder="Password"
      />
      <button type="submit">Sign Up</button>
    </form>
  );
}
```

### Creating Protected Routes
```tsx
"use client";
import { useAuth } from "@/hooks/useAuth";
import { useRouter } from "next/navigation";
import { useEffect } from "react";

export default function ProtectedPage() {
  const { isAuthenticated, isLoading } = useAuth();
  const router = useRouter();

  useEffect(() => {
    if (!isLoading && !isAuthenticated) {
      router.push("/login");
    }
  }, [isAuthenticated, isLoading, router]);

  if (isLoading) {
    return <div>Loading...</div>;
  }

  if (!isAuthenticated) {
    return null; // Redirect happens in effect
  }

  return (
    <div>
      <h1>Protected Content</h1>
      <p>This content is only visible to authenticated users.</p>
    </div>
  );
}
```

## Running the Application
1. Start your Better Auth server (backend)
2. Start your Next.js frontend: `npm run dev`
3. Navigate to http://localhost:3000 to access the application
4. Visit /signup to create an account or /login to sign in
5. The authentication system includes:
   - Secure JWT handling with HttpOnly cookies
   - Session persistence across browser sessions
   - Automatic token refresh with sliding window mechanism
   - Protected routes that redirect unauthenticated users
   - Proper error handling and loading states

## Security Features
- HttpOnly cookies for secure JWT storage
- Automatic session expiration and cleanup
- Security headers for API requests
- Input validation and sanitization
- Secure token transmission