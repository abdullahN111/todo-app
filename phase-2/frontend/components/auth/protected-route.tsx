'use client';

import { useEffect, useState } from 'react';
import { useRouter } from 'next/navigation';
import { useAuth } from '../../lib/hooks/use-auth';

interface ProtectedRouteProps {
  children: React.ReactNode;
  fallback?: React.ReactNode;
}

export const ProtectedRoute: React.FC<ProtectedRouteProps> = ({
  children,
  fallback = <div>Loading...</div>
}) => {
  const { isAuthenticated, isLoading } = useAuth();
  const router = useRouter();
  const [hasCheckedAuth, setHasCheckedAuth] = useState(false);

  useEffect(() => {
    if (!isLoading) {
      if (!isAuthenticated) {
        // Redirect to login with return URL
        const returnUrl = typeof window !== 'undefined' ? window.location.pathname : '/';
        router.push(`/login?return=${encodeURIComponent(returnUrl)}`);
      } else {
        setHasCheckedAuth(true);
      }
    }
  }, [isAuthenticated, isLoading, router]);

  if (isLoading || !hasCheckedAuth) {
    return fallback;
  }

  return <>{children}</>;
};