// Auth-Aware Navigation Utilities
// Utility functions for navigation that respect authentication state

import { useRouter } from 'next/navigation';

/**
 * Navigates to the appropriate home page based on authentication status
 * @param isAuthenticated - Whether the user is currently authenticated
 * @param router - Next.js router instance
 */
export function navigateToHome(isAuthenticated: boolean, router: any) {
  if (isAuthenticated) {
    router.push('/dashboard');
  } else {
    router.push('/');
  }
}

/**
 * Navigates to the appropriate auth page based on authentication status
 * @param isAuthenticated - Whether the user is currently authenticated
 * @param router - Next.js router instance
 * @param returnUrl - Optional return URL to redirect after auth flow
 */
export function navigateToAuthPage(
  isAuthenticated: boolean,
  router: any,
  returnUrl?: string
) {
  if (isAuthenticated) {
    // If already authenticated, redirect to dashboard or return URL
    router.push(returnUrl || '/dashboard');
  } else {
    // If not authenticated, redirect to login or signup
    const authPath = returnUrl ? `/login?return=${encodeURIComponent(returnUrl)}` : '/login';
    router.push(authPath);
  }
}

/**
 * Gets the appropriate redirect URL after authentication
 * @param returnUrlParam - Return URL from query parameters
 * @param defaultReturnUrl - Default return URL if none specified
 * @returns Safe redirect URL
 */
export function getRedirectUrl(
  returnUrlParam?: string,
  defaultReturnUrl: string = '/dashboard'
): string {
  // Basic validation to prevent open redirect vulnerabilities
  if (!returnUrlParam) {
    return defaultReturnUrl;
  }

  try {
    // Only allow relative URLs to prevent open redirects to external sites
    const url = new URL(returnUrlParam, 'http://localhost');
    if (url.origin === 'http://localhost') {
      return returnUrlParam;
    }
  } catch (e) {
    // If URL parsing fails, return default
    console.warn('Invalid return URL, using default', e);
  }

  return defaultReturnUrl;
}

/**
 * Guards navigation based on authentication status
 * @param isAuthenticated - Whether the user is currently authenticated
 * @param protectedPaths - Array of paths that require authentication
 * @param currentPath - Current path the user is trying to access
 * @returns boolean indicating if navigation should be allowed
 */
export function canNavigateToPath(
  isAuthenticated: boolean,
  protectedPaths: string[],
  currentPath: string
): boolean {
  const isProtected = protectedPaths.some(path =>
    currentPath.startsWith(path) || currentPath === path
  );

  // Allow navigation if:
  // - Path is not protected, OR
  // - Path is protected and user is authenticated
  return !isProtected || (isProtected && isAuthenticated);
}

/**
 * Generates a safe redirect URL that prevents open redirect vulnerabilities
 * @param url - Potential redirect URL
 * @returns Safe redirect URL
 */
export function createSafeRedirectUrl(url: string): string {
  if (!url) {
    return '/';
  }

  // Prevent protocol-based attacks (javascript:, data:, etc.)
  if (/^(javascript|data|vbscript|file|ftp|http[s]?:\/\/\w)/i.test(url)) {
    // If it's an external URL, return to home
    return '/';
  }

  // Only allow relative paths
  try {
    // This will throw if the URL is absolute (with domain)
    const parsed = new URL(url, 'http://localhost');
    if (parsed.origin !== 'http://localhost') {
      // External redirect, return to home
      return '/';
    }

    // It's a relative path, which is safe
    return url;
  } catch (e) {
    // If URL parsing fails, return to home
    return '/';
  }
}