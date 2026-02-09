// Session Expiry Checker Component
// Component that monitors session expiry and redirects when needed

'use client';

import { useEffect } from 'react';
import { useRouter } from 'next/navigation';
import { useAuth } from '@/lib/hooks/use-auth';

const SessionExpiryChecker: React.FC<{ children: React.ReactNode }> = ({ children }) => {
  const { isAuthenticated, logout } = useAuth();
  const router = useRouter();

  useEffect(() => {
    if (!isAuthenticated) return;

    // For now, we'll just pass through without session checking
    // since session expiry isn't implemented in the backend yet
    // This can be enhanced later when session management is added

  }, [isAuthenticated, logout, router]);

  return <>{children}</>;
};

export default SessionExpiryChecker;