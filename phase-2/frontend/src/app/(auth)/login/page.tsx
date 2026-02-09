'use client';

import { useState, useEffect } from 'react';
import Link from 'next/link';
import { useRouter } from 'next/navigation';
import { useAuth } from '@/lib/hooks/use-auth';
import LoginForm from '@/components/auth/LoginForm';

export default function LoginPage() {
  const [error, setError] = useState<string | null>(null);
  const { login, isAuthenticated, isLoading } = useAuth();
  const router = useRouter();

  // Redirect if already authenticated (after loading completes)
  useEffect(() => {
    if (!isLoading && isAuthenticated) {
      router.push('/todos');
    }
  }, [isAuthenticated, isLoading, router]);

  // Show loading while checking auth status
  if (isLoading) {
    return (
      <div className="flex justify-center items-center h-64">
        Loading...
      </div>
    );
  }

  // Don't render anything if authenticated (redirecting)
  if (isAuthenticated) {
    return null;
  }

  const handleLogin = async (email: string, password: string) => {
    try {
      setError(null);
      await login({ email, password });

      // Use replace instead of push to avoid going back to login
      router.replace('/todos');
    } catch (err: any) {
      setError(err.message || 'An error occurred during login');
    }
  };

  return (
    <>
      <div className="sm:mx-auto sm:w-full sm:max-w-md">
        <h2 className="mt-6 text-center text-3xl font-extrabold text-gray-900">
          Sign in to your account
        </h2>
        <p className="mt-2 text-center text-sm text-gray-600">
          Or{' '}
          <Link href="/signup" className="font-medium text-indigo-600 hover:text-indigo-500">
            create a new account
          </Link>
        </p>
      </div>

      <div className="mt-8 sm:mx-auto sm:w-full sm:max-w-md">
        <div className="bg-white py-8 px-4 shadow sm:rounded-lg sm:px-10">
          {error && (
            <div className="mb-4 text-red-600 text-sm">
              {error}
            </div>
          )}

          <LoginForm onSubmit={handleLogin} />

          <div className="mt-6">
            <div className="relative">
              <div className="absolute inset-0 flex items-center">
                <div className="w-full border-t border-gray-300" />
              </div>
              <div className="relative flex justify-center text-sm">
                <span className="px-2 bg-white text-gray-500">
                  Forgot your password?
                </span>
              </div>
            </div>

            <div className="mt-6 text-center text-sm text-gray-600">
              <Link href="/forgot-password" className="font-medium text-indigo-600 hover:text-indigo-500">
                Reset password
              </Link>
            </div>
          </div>
        </div>
      </div>
    </>
  );
}