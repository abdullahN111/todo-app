'use client';

import { useEffect, useState } from 'react';
import { useRouter } from 'next/navigation';
import { useAuth } from '../../lib/hooks/use-auth';

interface AuthGuardProps {
  children: React.ReactNode;
  fallback?: React.ReactNode;
  onUnauthenticated?: () => void;
}

export const AuthGuard: React.FC<AuthGuardProps> = ({
  children,
  fallback = <div>Validating authentication...</div>,
  onUnauthenticated
}) => {
  const { isAuthenticated, isLoading } = useAuth();
  const router = useRouter();
  const [isValidating, setIsValidating] = useState(true);

  useEffect(() => {
    if (!isLoading) {
      if (!isAuthenticated) {
        if (onUnauthenticated) {
          onUnauthenticated();
        } else {
          // Default behavior: redirect to login
          const returnUrl = typeof window !== 'undefined' ? window.location.pathname : '/';
          router.push(`/login?return=${encodeURIComponent(returnUrl)}`);
        }
      } else {
        setIsValidating(false);
      }
    }
  }, [isAuthenticated, isLoading, onUnauthenticated, router]);

  if (isValidating || isLoading) {
    return fallback;
  }

  return <>{children}</>;
};