'use client';

import Link from 'next/link';
import { useRouter } from 'next/navigation';
import { useAuth } from '@/lib/hooks/use-auth';

export default function Header() {
  const { user, isAuthenticated, logout } = useAuth();
  const router = useRouter();

  const handleLogout = async () => {
    await logout();
    router.push('/login');
  };

  return (
    <header className="bg-gradient-to-r from-indigo-600 to-purple-600 shadow-lg">
      <nav className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div className="flex justify-between h-16">
          <div className="flex items-center">
            <Link href="/" className="text-white font-bold text-2xl tracking-tight hover:text-indigo-100 transition-colors">
              ✓ Todo App
            </Link>
            {isAuthenticated && (
              <div className="ml-10 flex items-center space-x-2">
                <Link
                  href="/todos"
                  className="text-white hover:bg-white/10 px-4 py-2 rounded-lg text-sm font-medium transition-all duration-200 border border-transparent hover:border-white/20"
                >
                  My Tasks
                </Link>
              </div>
            )}
          </div>

          <div className="flex items-center space-x-3">
            {isAuthenticated ? (
              <>
                <div className="flex items-center space-x-3 bg-white/10 backdrop-blur-sm px-3 py-1.5 rounded-full border border-white/20">
                  <div className="h-8 w-8 rounded-full bg-gradient-to-br from-white to-indigo-100 flex items-center justify-center shadow-sm">
                    <span className="text-indigo-600 font-bold text-sm">
                      {user?.username?.charAt(0).toUpperCase() || user?.email?.charAt(0).toUpperCase() || 'U'}
                    </span>
                  </div>
                  <span className="text-white text-sm font-medium hidden sm:block">
                    {user?.username || user?.email}
                  </span>
                </div>
                <button
                  onClick={handleLogout}
                  className="text-white hover:bg-red-500/80 px-4 py-2 rounded-lg text-sm font-medium transition-all duration-200 border border-white/20 hover:border-red-400"
                >
                  Logout
                </button>
              </>
            ) : (
              <>
                <Link
                  href="/login"
                  className="text-white hover:bg-white/10 px-4 py-2 rounded-lg text-sm font-medium transition-all duration-200 border border-transparent hover:border-white/20"
                >
                  Login
                </Link>
                <Link
                  href="/signup"
                  className="bg-white text-indigo-600 hover:bg-indigo-50 px-5 py-2 rounded-lg text-sm font-semibold shadow-sm hover:shadow transition-all duration-200"
                >
                  Sign Up
                </Link>
              </>
            )}
          </div>
        </div>
      </nav>
    </header>
  );
}
