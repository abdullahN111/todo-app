'use client';

import React, { createContext, useContext, useEffect, useState, useCallback } from 'react';
import { TokenManager } from './token-manager';
import { AuthContextType, User } from './types';

// Get base URL from environment variable
const API_BASE_URL = process.env.NEXT_PUBLIC_API_BASE_URL || 'http://localhost:8000';

const AuthContext = createContext<AuthContextType | undefined>(undefined);

export { AuthContext };

export const AuthProvider: React.FC<{ children: React.ReactNode }> = ({ children }) => {
  const [user, setUser] = useState<User | null>(null);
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
          const decodedPayload = TokenManager.decodeTokenPayload(storedToken);
          // JWT uses 'sub' for user ID, map it to our User type
          setUser({
            id: decodedPayload.sub,
            email: decodedPayload.email,
            username: decodedPayload.email?.split('@')[0], // Fallback username from email
          });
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
    // Convert credentials to form data format for the backend
    const formData = new FormData();
    Object.entries(credentials).forEach(([key, value]) => {
      formData.append(key, value as string);
    });

    const response = await fetch(`${API_BASE_URL}/auth/login`, {
      method: 'POST',
      body: formData,
      credentials: 'include'
    });

    if (response.ok) {
      const data = await response.json();
      const { access_token: newToken, user: userData } = data;

      // Store token
      TokenManager.setToken(newToken);

      // Update state - ensure id is a string
      setToken(newToken);
      setUser({
        id: String(userData.id),
        email: userData.email,
        username: userData.username,
        name: userData.username
      });
    } else {
      const errorData = await response.json().catch(() => ({}));
      throw new Error(errorData.detail || 'Login failed');
    }
  };

  const signup = async (credentials: any) => {
    // Convert credentials to form data format for the backend
    // Backend expects: username, email, password
    const formData = new FormData();
    formData.append('username', credentials.name || credentials.username);
    formData.append('email', credentials.email);
    formData.append('password', credentials.password);

    const response = await fetch(`${API_BASE_URL}/auth/register`, {
      method: 'POST',
      body: formData,
      credentials: 'include'
    });

    if (response.ok) {
      const data = await response.json();
      const { access_token: newToken, user: userData } = data;

      // Store token
      TokenManager.setToken(newToken);

      // Update state - ensure id is a string
      setToken(newToken);
      setUser({
        id: String(userData.id),
        email: userData.email,
        username: userData.username,
        name: userData.username
      });
    } else {
      const errorData = await response.json().catch(() => ({}));
      throw new Error(errorData.detail || 'Signup failed');
    }
  };

  const logout = async () => {
    // Clear token from storage
    TokenManager.clearToken();
    setToken(null);
    setUser(null);

    // Optionally call backend logout endpoint
    try {
      await fetch(`${API_BASE_URL}/auth/logout`, { method: 'POST' });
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
        const refreshResponse = await fetch(`${API_BASE_URL}/auth/refresh`, {
          method: 'POST',
          headers: {
            'Content-Type': 'application/json',
            'Authorization': `Bearer ${currentToken}`
          }
        });

        if (refreshResponse.ok) {
          const { access_token: newToken } = await refreshResponse.json();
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
      signup,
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
