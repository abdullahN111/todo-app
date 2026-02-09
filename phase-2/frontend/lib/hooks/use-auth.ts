import { useContext } from 'react';
import { AuthContextType } from '../auth/types';
import { AuthContext } from '../auth/auth-provider';

// Note: This hook should be used within an AuthProvider context
export const useAuth = (): AuthContextType => {
  const context = useContext(AuthContext);
  if (context === undefined) {
    throw new Error('useAuth must be used within an AuthProvider');
  }
  return context;
};