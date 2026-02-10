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
      <div className="flex flex-col justify-center items-center h-64 space-y-4">
        <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-indigo-600"></div>
        <p className="text-gray-600 font-medium">Checking authentication...</p>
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
      // Use replace instead of push to avoid going back to signup
      router.replace('/todos');
    } catch (err: any) {
      setError(err.message || 'An error occurred during signup');
    }
  };

  return (
    <>
      <div className="sm:mx-auto sm:w-full sm:max-w-md">
        <div className="text-center mb-8">
          <div className="inline-flex items-center justify-center w-16 h-16 bg-gradient-to-br from-indigo-600 to-purple-600 rounded-2xl shadow-lg mb-4">
            <span className="text-3xl">✓</span>
          </div>
          <h2 className="text-3xl font-bold text-gray-900">
            Create your account
          </h2>
          <p className="mt-2 text-gray-600">
            Already have an account?{' '}
            <Link href="/login" className="font-semibold text-indigo-600 hover:text-indigo-500 transition-colors">
              Sign in here
            </Link>
          </p>
        </div>
      </div>

      <div className="sm:mx-auto sm:w-full sm:max-w-md">
        <div className="bg-white py-8 px-6 shadow-xl rounded-2xl border border-gray-100 sm:px-10">
          {error && (
            <div className="mb-6 bg-red-50 border-l-4 border-red-400 p-4 rounded-r-lg">
              <div className="flex items-center">
                <div className="flex-shrink-0">
                  <span className="text-red-400 text-xl">⚠️</span>
                </div>
                <div className="ml-3">
                  <p className="text-sm text-red-700 font-medium">{error}</p>
                </div>
              </div>
            </div>
          )}

          <SignupForm onSubmit={handleSignup} />

          <div className="mt-6 text-center text-xs text-gray-500">
            By signing up, you agree to our{' '}
            <span className="text-indigo-600 hover:text-indigo-500 cursor-pointer">Terms of Service</span>
            {' '}and{' '}
            <span className="text-indigo-600 hover:text-indigo-500 cursor-pointer">Privacy Policy</span>.
          </div>
        </div>
      </div>
    </>
  );
}