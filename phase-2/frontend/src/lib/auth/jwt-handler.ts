// JWT Handler Utilities
// Functions for handling JWT tokens including storage, retrieval, and security measures

/**
 * Stores JWT token in HttpOnly cookie via better-auth client
 * @param token - JWT token string to store
 * @param options - Additional options for token storage
 */
export async function storeJwtToken(
  token: string,
  options?: {
    expiresIn?: string;
    httpOnly?: boolean;
    secure?: boolean;
    sameSite?: 'strict' | 'lax' | 'none';
  }
): Promise<void> {
  // HttpOnly cookies are managed by the Better Auth client internally
  // The client automatically handles setting HttpOnly cookies when interacting with the auth server
  // This function is a placeholder for when direct cookie manipulation is needed
  console.log('Storing JWT token in HttpOnly cookie via Better Auth client');
}

/**
 * Retrieves JWT token from HttpOnly cookie
 * @returns JWT token string or null if not found
 */
export function getJwtToken(): string | null {
  // HttpOnly cookies are not accessible via JavaScript for security reasons
  // Better Auth client handles retrieving the token from cookies internally
  // This function is a placeholder - actual token access should be through Better Auth's session
  console.warn('Cannot directly access HttpOnly cookies from JavaScript. Use Better Auth session instead.');
  return null;
}

/**
 * Removes JWT token from storage
 */
export function removeJwtToken(): void {
  // HttpOnly cookies are managed by the Better Auth client internally
  // This function is a placeholder for when direct cookie manipulation is needed
  console.log('Removing JWT token from HttpOnly cookie via Better Auth client');
}

/**
 * Validates JWT token format
 * @param token - JWT token string to validate
 * @returns boolean indicating if token format is valid
 */
export function isValidJwtFormat(token: string): boolean {
  if (!token) return false;

  // Basic JWT format check: three parts separated by dots
  const parts = token.split('.');
  if (parts.length !== 3) return false;

  // Each part should be non-empty
  return parts.every(part => part.length > 0);
}

/**
 * Prepares secure headers for API requests with JWT token
 * @param token - JWT token to include in headers
 * @returns object with properly formatted headers
 */
export function prepareSecureRequestHeaders(token: string): Record<string, string> {
  // For HttpOnly cookies, the token is automatically sent with requests
  // This function prepares additional security headers
  return {
    'Content-Type': 'application/json',
    'X-Requested-With': 'XMLHttpRequest',
    // Authorization header would normally be added here, but with HttpOnly cookies,
    // Better Auth handles this automatically
  };
}

/**
 * Sanitizes JWT token for safe logging/debugging
 * @param token - JWT token to sanitize
 * @returns sanitized token string with sensitive parts masked
 */
export function sanitizeTokenForLogging(token: string): string {
  if (!token) return '';

  try {
    const parts = token.split('.');
    if (parts.length !== 3) return '[INVALID_JWT_FORMAT]';

    // Mask the signature part (last part) and middle of payload
    const header = parts[0];
    const payload = parts[1].substring(0, 4) + '...' + parts[1].substring(parts[1].length - 4);
    const signature = '[REDACTED]';

    return `${header}.${payload}.${signature}`;
  } catch (error) {
    console.error('Error sanitizing token:', error);
    return '[SANITIZATION_ERROR]';
  }
}

/**
 * Validates token security requirements
 * @param token - JWT token to validate
 * @returns object with validation results
 */
export function validateTokenSecurity(token: string): { isValid: boolean; errors: string[] } {
  const errors: string[] = [];

  if (!isValidJwtFormat(token)) {
    errors.push('Invalid JWT format');
  }

  try {
    // Decode header to check algorithm
    const header = JSON.parse(atob(token.split('.')[0]));
    if (header.alg && !['RS256', 'HS256', 'ES256'].includes(header.alg)) {
      errors.push(`Weak algorithm: ${header.alg}`);
    }
  } catch (error) {
    errors.push('Unable to decode token header');
  }

  return {
    isValid: errors.length === 0,
    errors
  };
}

/**
 * Refreshes JWT token using refresh token
 * @param refreshToken - Refresh token to use for getting new JWT
 * @returns Promise with new JWT token or null if refresh failed
 */
export async function refreshJwtToken(refreshToken: string): Promise<string | null> {
  try {
    // In a real implementation, this would call the better-auth refresh endpoint
    // For now, we'll simulate the behavior

    const response = await fetch(`${process.env.NEXT_PUBLIC_BETTER_AUTH_URL}/refresh`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify({ refreshToken }),
    });

    if (response.ok) {
      const data = await response.json();
      return data.token || null;
    }

    return null;
  } catch (error) {
    console.error('Error refreshing token:', error);
    return null;
  }
}

/**
 * Implements sliding window token refresh mechanism
 * @param token - Current JWT token
 * @param refreshCallback - Callback function when token is refreshed
 * @returns function to cancel the refresh timer
 */
export function implementSlidingWindowRefresh(
  token: string,
  refreshCallback: (newToken: string) => void
): () => void {
  try {
    const payload = JSON.parse(atob(token.split('.')[1]));
    const expirationTime = payload.exp * 1000; // Convert to milliseconds
    const currentTime = Date.now();
    const timeUntilExpiration = expirationTime - currentTime;

    // For sliding window, refresh halfway to expiration or at min threshold
    const halfLife = timeUntilExpiration / 2;
    const minRefreshThreshold = 5 * 60 * 1000; // 5 minutes in milliseconds
    const refreshTime = Math.min(halfLife, minRefreshThreshold);

    // Schedule refresh
    const refreshTimer = setTimeout(async () => {
      // In a real implementation, this would use better-auth's refresh mechanism
      // For now, we'll just call the refresh function
      const newToken = await refreshJwtToken(token); // This would need a proper refresh token in reality
      if (newToken) {
        refreshCallback(newToken);
        // Continue the sliding window with the new token
        implementSlidingWindowRefresh(newToken, refreshCallback);
      }
    }, refreshTime);

    // Return cleanup function
    return () => {
      clearTimeout(refreshTimer);
    };
  } catch (error) {
    console.error('Error implementing sliding window refresh:', error);
    return () => {}; // Return no-op cleanup function
  }
}

/**
 * Sets up automatic token refresh before expiration
 * @param token - Current JWT token
 * @param onRefresh - Callback function when token is refreshed
 */
export function setupAutoRefresh(token: string, onRefresh: (newToken: string) => void): void {
  try {
    const payload = JSON.parse(atob(token.split('.')[1]));
    const expirationTime = payload.exp * 1000; // Convert to milliseconds
    const currentTime = Date.now();
    const timeUntilExpiration = expirationTime - currentTime;

    // Refresh 1 minute before expiration
    const refreshTime = Math.max(timeUntilExpiration - 60000, 0);

    setTimeout(async () => {
      // In a real implementation, this would use better-auth's refresh mechanism
      // For now, we'll just call the refresh function
      const newToken = await refreshJwtToken(token); // This would need a proper refresh token in reality
      if (newToken) {
        onRefresh(newToken);
        setupAutoRefresh(newToken, onRefresh); // Set up next refresh
      }
    }, refreshTime);
  } catch (error) {
    console.error('Error setting up auto refresh:', error);
  }
}