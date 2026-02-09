'use client';

import { useEffect } from 'react';
import { useRouter } from 'next/navigation';
import { AuthUtils } from '../../lib/utils/auth-utils';

interface ExpiredSessionProps {
  message?: string;
  redirectUrl?: string;
}

export const ExpiredSession: React.FC<ExpiredSessionProps> = ({
  message = 'Your session has expired. Please log in again.',
  redirectUrl = '/login'
}) => {
  const router = useRouter();

  useEffect(() => {
    // Optionally log the session expiration event
    console.log('Session expired notification displayed');

    // Redirect after a short delay to allow user to read the message
    const timer = setTimeout(() => {
      router.push(redirectUrl);
    }, 3000); // 3 second delay before redirect

    return () => clearTimeout(timer);
  }, [redirectUrl, router]);

  return (
    <div className="flex flex-col items-center justify-center min-h-screen bg-gray-50 p-4">
      <div className="bg-white p-8 rounded-lg shadow-md max-w-md w-full text-center">
        <h2 className="text-xl font-bold text-red-600 mb-4">Session Expired</h2>
        <p className="text-gray-700 mb-6">{message}</p>
        <div className="animate-spin rounded-full h-8 w-8 border-b-2 border-blue-500 mx-auto"></div>
        <p className="mt-4 text-sm text-gray-500">Redirecting to login...</p>
      </div>
    </div>
  );
};