'use client';

import { useState, useEffect } from 'react';
import Link from 'next/link';
import { useRouter } from 'next/navigation';
import { useAuth } from '@/lib/hooks/use-auth';
import SignupForm from '@/components/auth/SignupForm';

export default function SignupPage() {
  const [error, setError] = useState<string | null>(null);
  const { signup, isAuthenticated, isLoading } = useAuth();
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

  const handleSignup = async (email: string, password: string, name: string) => {
    try {
      setError(null);
      await signup({ email, password, name });

      // On successful signup, user should be automatically logged in
      // Redirect to todos
      router.push('/todos');
    } catch (err: any) {
      setError(err.message || 'An error occurred during signup');
    }
  };

  return (
    <>
      <div className="sm:mx-auto sm:w-full sm:max-w-md">
        <h2 className="mt-6 text-center text-3xl font-extrabold text-gray-900">
          Create a new account
        </h2>
        <p className="mt-2 text-center text-sm text-gray-600">
          Or{' '}
          <Link href="/login" className="font-medium text-indigo-600 hover:text-indigo-500">
            sign in to your existing account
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

          <SignupForm onSubmit={handleSignup} />

          <div className="mt-6 text-center text-sm text-gray-600">
            By signing up, you agree to our Terms of Service and Privacy Policy.
          </div>
        </div>
      </div>
    </>
  );
}