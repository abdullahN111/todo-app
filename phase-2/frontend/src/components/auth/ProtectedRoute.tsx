// ProtectedRoute Component
// Higher-order component for protecting routes that require authentication
// Handles redirection for expired sessions

import { useEffect, useState } from 'react';
import { useRouter } from 'next/navigation';
import { useAuth } from '@/lib/hooks/use-auth';

interface ProtectedRouteProps {
  children: React.ReactNode;
  fallback?: React.ReactNode;
}

const ProtectedRoute: React.FC<ProtectedRouteProps> = ({
  children,
  fallback = null
}) => {
  const { isAuthenticated, isLoading } = useAuth();
  const router = useRouter();
  const [checked, setChecked] = useState(false);

  useEffect(() => {
    if (!isLoading) {
      if (!isAuthenticated) {
        // Redirect to login if not authenticated
        router.push('/login');
      } else {
        // Session is valid, mark as checked
        setChecked(true);
      }
    }
  }, [isAuthenticated, isLoading, router]);

  // Show fallback while checking auth status or if not authenticated
  if (isLoading || !checked || !isAuthenticated) {
    return fallback;
  }

  return <>{children}</>;
};

export default ProtectedRoute;