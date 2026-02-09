# Quickstart: Frontend Auth-Aware API Client

## Overview
This guide explains how to implement and integrate the auth-aware API client in the frontend application to ensure secure, authenticated communication with the backend.

## Prerequisites
- Next.js 14+ application with App Router
- Better Auth configured for backend authentication
- Existing API endpoints that expect JWT tokens in Authorization header
- React 18+ for context management

## Implementation Steps

### 1. Set up Authentication Context
First, create the authentication context to manage authentication state:

```typescript
// frontend/lib/auth/auth-provider.tsx
'use client';

import React, { createContext, useContext, useEffect, useState, useCallback } from 'react';
import { TokenManager } from './token-manager';
import { AuthUtils } from '../utils/auth-utils';

interface AuthContextType {
  user: any | null;
  token: string | null;
  isAuthenticated: boolean;
  isLoading: boolean;
  login: (credentials: any) => Promise<void>;
  logout: () => Promise<void>;
  refreshAuth: () => Promise<boolean>;
}

const AuthContext = createContext<AuthContextType | undefined>(undefined);

export const AuthProvider: React.FC<{ children: React.ReactNode }> = ({ children }) => {
  const [user, setUser] = useState<any | null>(null);
  const [token, setToken] = useState<string | null>(null);
  const [isLoading, setIsLoading] = useState(true);

  // Check for existing token on mount
  useEffect(() => {
    const initializeAuth = async () => {
      const storedToken = TokenManager.getToken();
      if (storedToken) {
        const isValid = await TokenManager.validateToken(storedToken);
        if (isValid) {
          setToken(storedToken);
          // Decode token to get user info
          const decodedUser = AuthUtils.decodeTokenPayload(storedToken);
          setUser(decodedUser);
        } else {
          // Token is invalid, remove it
          TokenManager.clearToken();
        }
      }
      setIsLoading(false);
    };

    initializeAuth();
  }, []);

  const login = async (credentials: any) => {
    // Call your login API endpoint
    const response = await fetch('/api/auth/login', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(credentials)
    });

    if (response.ok) {
      const data = await response.json();
      const { token, user } = data;

      TokenManager.setToken(token);
      setToken(token);
      setUser(user);
    } else {
      throw new Error('Login failed');
    }
  };

  const logout = async () => {
    // Clear token from storage
    TokenManager.clearToken();
    setToken(null);
    setUser(null);

    // Optionally call backend logout endpoint
    try {
      await fetch('/api/auth/logout', { method: 'POST' });
    } catch (error) {
      console.error('Logout error:', error);
    }
  };

  const refreshAuth = async (): Promise<boolean> => {
    // Implement token refresh logic if needed
    // This is a simplified version
    const currentToken = TokenManager.getToken();
    if (!currentToken) {
      return false;
    }

    const isValid = await TokenManager.validateToken(currentToken);
    if (!isValid) {
      // Try to refresh the token
      try {
        const refreshResponse = await fetch('/api/auth/refresh', {
          method: 'POST',
          headers: {
            'Content-Type': 'application/json',
            'Authorization': `Bearer ${currentToken}`
          }
        });

        if (refreshResponse.ok) {
          const { token: newToken } = await refreshResponse.json();
          TokenManager.setToken(newToken);
          setToken(newToken);
          return true;
        }
      } catch (error) {
        console.error('Token refresh failed:', error);
      }

      // If refresh failed, clear auth state
      logout();
      return false;
    }

    return true;
  };

  return (
    <AuthContext.Provider value={{
      user,
      token,
      isAuthenticated: !!token,
      isLoading,
      login,
      logout,
      refreshAuth
    }}>
      {children}
    </AuthContext.Provider>
  );
};

export const useAuth = () => {
  const context = useContext(AuthContext);
  if (context === undefined) {
    throw new Error('useAuth must be used within an AuthProvider');
  }
  return context;
};
```

### 2. Create Token Manager
Implement secure token storage and validation:

```typescript
// frontend/lib/auth/token-manager.ts
export class TokenManager {
  private static readonly TOKEN_KEY = 'auth_token';
  private static readonly REFRESH_TOKEN_KEY = 'refresh_token';

  static getToken(): string | null {
    // Try httpOnly cookie first, then localStorage
    const token = this.getTokenFromCookie();
    if (token) return token;

    if (typeof window !== 'undefined') {
      return localStorage.getItem(this.TOKEN_KEY);
    }
    return null;
  }

  static setToken(token: string): void {
    if (typeof window !== 'undefined') {
      localStorage.setItem(this.TOKEN_KEY, token);
    }
  }

  static clearToken(): void {
    if (typeof window !== 'undefined') {
      localStorage.removeItem(this.TOKEN_KEY);
    }
    // Also clear httpOnly cookie if possible
    document.cookie = `${this.TOKEN_KEY}=; expires=Thu, 01 Jan 1970 00:00:00 UTC; path=/;`;
  }

  static getRefreshToken(): string | null {
    if (typeof window !== 'undefined') {
      return localStorage.getItem(this.REFRESH_TOKEN_KEY);
    }
    return null;
  }

  static setRefreshToken(refreshToken: string): void {
    if (typeof window !== 'undefined') {
      localStorage.setItem(this.REFRESH_TOKEN_KEY, refreshToken);
    }
  }

  private static getTokenFromCookie(): string | null {
    if (typeof document === 'undefined') return null;

    const name = `${this.TOKEN_KEY}=`;
    const decodedCookie = decodeURIComponent(document.cookie);
    const ca = decodedCookie.split(';');
    for (let i = 0; i < ca.length; i++) {
      let c = ca[i];
      while (c.charAt(0) === ' ') {
        c = c.substring(1);
      }
      if (c.indexOf(name) === 0) {
        return c.substring(name.length, c.length);
      }
    }
    return null;
  }

  static async validateToken(token: string): Promise<boolean> {
    try {
      // Decode the token to check expiration
      const payload = this.decodeTokenPayload(token);
      if (!payload) return false;

      const currentTime = Math.floor(Date.now() / 1000);
      return payload.exp > currentTime;
    } catch (error) {
      console.error('Token validation error:', error);
      return false;
    }
  }

  static decodeTokenPayload(token: string): any {
    try {
      const base64Url = token.split('.')[1];
      const base64 = base64Url.replace(/-/g, '+').replace(/_/g, '/');
      const jsonPayload = decodeURIComponent(atob(base64).split('').map(c =>
        '%' + ('00' + c.charCodeAt(0).toString(16)).slice(-2)
      ).join(''));

      return JSON.parse(jsonPayload);
    } catch (error) {
      console.error('Token decoding error:', error);
      return null;
    }
  }

  static isTokenExpiringSoon(token: string, thresholdSeconds: number = 300): boolean {
    const payload = this.decodeTokenPayload(token);
    if (!payload || !payload.exp) return true;

    const currentTime = Math.floor(Date.now() / 1000);
    const timeUntilExpiry = payload.exp - currentTime;

    return timeUntilExpiry < thresholdSeconds;
  }
}
```

### 3. Create Auth-Aware API Client
Build the centralized API client with JWT injection:

```typescript
// frontend/lib/auth/api-client.ts
import axios, { AxiosInstance, AxiosRequestConfig, AxiosResponse, AxiosError } from 'axios';
import { TokenManager } from './token-manager';
import { AuthUtils } from '../utils/auth-utils';

class ApiClient {
  private client: AxiosInstance;
  private readonly baseURL: string;

  constructor(baseURL: string = process.env.NEXT_PUBLIC_API_BASE_URL || '') {
    this.baseURL = baseURL;

    this.client = axios.create({
      baseURL,
      timeout: 10000,
      headers: {
        'Content-Type': 'application/json',
      },
    });

    // Add request interceptor to inject JWT token
    this.client.interceptors.request.use(
      async (config: AxiosRequestConfig) => {
        const token = TokenManager.getToken();

        if (token) {
          config.headers!.Authorization = `Bearer ${token}`;
        }

        return config;
      },
      (error: AxiosError) => {
        return Promise.reject(error);
      }
    );

    // Add response interceptor to handle 401 responses globally
    this.client.interceptors.response.use(
      (response: AxiosResponse) => {
        return response;
      },
      async (error: AxiosError) => {
        const originalRequest = error.config as AxiosRequestConfig & { _retry?: boolean };

        if (error.response?.status === 401 && !originalRequest._retry) {
          originalRequest._retry = true;

          try {
            // Try to refresh the token
            const token = TokenManager.getToken();
            if (token && TokenManager.isTokenExpiringSoon(token)) {
              // Attempt token refresh
              const refreshSuccess = await AuthUtils.refreshAuthToken();

              if (refreshSuccess) {
                // Retry the original request with new token
                const newToken = TokenManager.getToken();
                if (newToken) {
                  originalRequest.headers!.Authorization = `Bearer ${newToken}`;
                  return this.client(originalRequest);
                }
              }
            }

            // If refresh failed, logout user
            AuthUtils.handleAuthFailure();
          } catch (refreshError) {
            console.error('Token refresh failed:', refreshError);
            AuthUtils.handleAuthFailure();
          }
        }

        return Promise.reject(error);
      }
    );
  }

  // Generic request methods
  async get<T>(url: string, config?: AxiosRequestConfig): Promise<AxiosResponse<T>> {
    return this.client.get<T>(url, config);
  }

  async post<T>(url: string, data?: any, config?: AxiosRequestConfig): Promise<AxiosResponse<T>> {
    return this.client.post<T>(url, data, config);
  }

  async put<T>(url: string, data?: any, config?: AxiosRequestConfig): Promise<AxiosResponse<T>> {
    return this.client.put<T>(url, data, config);
  }

  async delete<T>(url: string, config?: AxiosRequestConfig): Promise<AxiosResponse<T>> {
    return this.client.delete<T>(url, config);
  }

  async patch<T>(url: string, data?: any, config?: AxiosRequestConfig): Promise<AxiosResponse<T>> {
    return this.client.patch<T>(url, data, config);
  }
}

export const apiClient = new ApiClient();
```

### 4. Create Authentication Utility Functions
Implement helper functions for auth-related operations:

```typescript
// frontend/lib/utils/auth-utils.ts
import { TokenManager } from '../auth/token-manager';

export class AuthUtils {
  static decodeTokenPayload(token: string): any {
    return TokenManager.decodeTokenPayload(token);
  }

  static async refreshAuthToken(): Promise<boolean> {
    try {
      const refreshToken = TokenManager.getRefreshToken();
      if (!refreshToken) {
        return false;
      }

      const response = await fetch('/api/auth/refresh', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
          'Authorization': `Bearer ${refreshToken}`
        }
      });

      if (response.ok) {
        const { token, refreshToken: newRefreshToken } = await response.json();
        TokenManager.setToken(token);
        if (newRefreshToken) {
          TokenManager.setRefreshToken(newRefreshToken);
        }
        return true;
      }

      return false;
    } catch (error) {
      console.error('Token refresh error:', error);
      return false;
    }
  }

  static handleAuthFailure(): void {
    // Clear stored tokens
    TokenManager.clearToken();

    // Redirect to login page
    if (typeof window !== 'undefined') {
      window.location.href = '/auth/login';
    }
  }

  static async validateCurrentUser(): Promise<boolean> {
    const token = TokenManager.getToken();
    if (!token) {
      return false;
    }

    const isValid = await TokenManager.validateToken(token);
    if (!isValid) {
      // Token is invalid, clear it
      TokenManager.clearToken();
      return false;
    }

    return true;
  }

  static getCurrentUserId(): string | null {
    const token = TokenManager.getToken();
    if (!token) return null;

    const payload = this.decodeTokenPayload(token);
    return payload?.sub || payload?.userId || null;
  }
}
```

### 5. Create Protected Route Component
Implement a component to protect routes that require authentication:

```typescript
// frontend/components/auth/protected-route.tsx
'use client';

import { useEffect, useState } from 'react';
import { useRouter } from 'next/navigation';
import { useAuth } from '../../lib/auth/auth-provider';

interface ProtectedRouteProps {
  children: React.ReactNode;
  fallback?: React.ReactNode;
  roles?: string[]; // Optional role-based access
}

export const ProtectedRoute: React.FC<ProtectedRouteProps> = ({
  children,
  fallback = <div>Loading...</div>,
  roles = []
}) => {
  const { isAuthenticated, isLoading, user } = useAuth();
  const router = useRouter();
  const [hasCheckedAuth, setHasCheckedAuth] = useState(false);

  useEffect(() => {
    if (!isLoading) {
      // Check if user has required roles (if specified)
      const hasRequiredRole = roles.length === 0 ||
        (user && roles.some(role => user.roles?.includes(role)));

      if (!isAuthenticated || !hasRequiredRole) {
        // Redirect to login with return URL
        const returnUrl = typeof window !== 'undefined' ? window.location.pathname : '/';
        router.push(`/auth/login?return=${encodeURIComponent(returnUrl)}`);
      } else {
        setHasCheckedAuth(true);
      }
    }
  }, [isAuthenticated, isLoading, user, roles, router]);

  if (isLoading || !hasCheckedAuth) {
    return fallback;
  }

  return <>{children}</>;
};
```

### 6. Integrate with Task Service
Update the task service to respect user isolation:

```typescript
// frontend/services/tasks/task-service.ts
import { apiClient } from '../../lib/auth/api-client';
import { AuthUtils } from '../../lib/utils/auth-utils';

interface Task {
  id: string;
  title: string;
  description: string;
  completed: boolean;
  userId: string;
  createdAt: string;
  updatedAt: string;
}

interface TaskFilter {
  userId?: string;
  status?: 'active' | 'completed' | 'all';
}

export class TaskService {
  // Get tasks for the authenticated user only
  static async getUserTasks(filter?: TaskFilter): Promise<Task[]> {
    const userId = AuthUtils.getCurrentUserId();
    if (!userId) {
      throw new Error('User not authenticated');
    }

    // Ensure filter.userId matches authenticated user (prevent cross-user access)
    if (filter?.userId && filter.userId !== userId) {
      throw new Error('Unauthorized: Cannot access other user\'s tasks');
    }

    const params = new URLSearchParams({
      ...(filter || {}),
      userId: userId, // Force the request to use authenticated user's ID
    }).toString();

    const response = await apiClient.get(`/api/${userId}/tasks?${params}`);
    return response.data;
  }

  // Get a specific task for the authenticated user
  static async getUserTask(taskId: string): Promise<Task> {
    const userId = AuthUtils.getCurrentUserId();
    if (!userId) {
      throw new Error('User not authenticated');
    }

    const response = await apiClient.get(`/api/${userId}/tasks/${taskId}`);
    return response.data;
  }

  // Create a task for the authenticated user
  static async createTask(taskData: Partial<Task>): Promise<Task> {
    const userId = AuthUtils.getCurrentUserId();
    if (!userId) {
      throw new Error('User not authenticated');
    }

    // Ensure the task is created for the authenticated user
    const taskPayload = {
      ...taskData,
      userId: userId
    };

    const response = await apiClient.post(`/api/${userId}/tasks`, taskPayload);
    return response.data;
  }

  // Update a task for the authenticated user
  static async updateTask(taskId: string, taskData: Partial<Task>): Promise<Task> {
    const userId = AuthUtils.getCurrentUserId();
    if (!userId) {
      throw new Error('User not authenticated');
    }

    const response = await apiClient.put(`/api/${userId}/tasks/${taskId}`, taskData);
    return response.data;
  }

  // Delete a task for the authenticated user
  static async deleteTask(taskId: string): Promise<void> {
    const userId = AuthUtils.getCurrentUserId();
    if (!userId) {
      throw new Error('User not authenticated');
    }

    await apiClient.delete(`/api/${userId}/tasks/${taskId}`);
  }

  // Update task completion status
  static async updateTaskCompletion(taskId: string, completed: boolean): Promise<Task> {
    const userId = AuthUtils.getCurrentUserId();
    if (!userId) {
      throw new Error('User not authenticated');
    }

    const response = await apiClient.patch(`/api/${userId}/tasks/${taskId}/complete`, {
      is_completed: completed
    });
    return response.data;
  }
}
```

## Testing the Implementation

### Manual Testing
1. Authenticate as a user and verify the token is stored
2. Make API requests and verify the JWT token is attached to headers
3. Simulate a 401 response and verify the global handler redirects to login
4. Verify that users can only access their own tasks
5. Test session expiration and token refresh functionality

### Automated Testing
Create tests to verify the auth-aware client functionality:

```typescript
// Example test for auth-aware API client
describe('Auth-Aware API Client', () => {
  it('attaches JWT token to requests', async () => {
    // Mock token storage
    TokenManager.setToken('fake-jwt-token');

    // Make a request
    const response = await apiClient.get('/api/tasks');

    // Verify token was attached to request
    expect(response.config.headers.Authorization).toBe('Bearer fake-jwt-token');
  });

  it('handles 401 responses globally', async () => {
    // Mock a 401 response
    jest.spyOn(axios, 'create').mockReturnValue(axios.create());

    // Set up interceptor to handle 401
    const consoleSpy = jest.spyOn(console, 'error').mockImplementation();

    // Trigger 401 response
    // Verify redirect to login page
    expect(window.location.href).toContain('/auth/login');
  });

  it('respects user isolation in task service', async () => {
    // Mock authenticated user
    AuthUtils.getCurrentUserId = jest.fn().mockReturnValue('user-123');

    // Try to access another user's tasks (should fail)
    await expect(TaskService.getUserTasks({ userId: 'user-456' }))
      .rejects.toThrow('Unauthorized: Cannot access other user\'s tasks');
  });
});
```

## Security Verification
- JWT tokens are securely stored and validated
- All API requests include proper authorization headers
- 401 responses trigger appropriate logout/redirect
- Frontend enforces user isolation to prevent cross-user data access
- Token refresh occurs seamlessly without user intervention