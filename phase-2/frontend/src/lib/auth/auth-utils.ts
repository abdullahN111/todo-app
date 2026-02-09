// Authentication Utility Functions
// Helper functions for various authentication-related operations

/**
 * Checks if a JWT token is expired
 * @param token - JWT token string
 * @returns boolean indicating if token is expired
 */
export function isTokenExpired(token: string): boolean {
  try {
    const payload = JSON.parse(atob(token.split('.')[1]));
    const currentTime = Math.floor(Date.now() / 1000);
    return payload.exp < currentTime;
  } catch (error) {
    console.error('Error decoding token:', error);
    return true; // If we can't decode it, treat as expired
  }
}

/**
 * Checks if a session is expired based on token expiration
 * @param token - JWT token string
 * @returns boolean indicating if session is expired
 */
export function isSessionExpired(token: string): boolean {
  return isTokenExpired(token);
}

/**
 * Checks if a session is about to expire (within the next 5 minutes)
 * @param token - JWT token string
 * @returns boolean indicating if session is about to expire
 */
export function isSessionAboutToExpire(token: string): boolean {
  try {
    const payload = JSON.parse(atob(token.split('.')[1]));
    const currentTime = Math.floor(Date.now() / 1000);
    const fiveMinutesInSeconds = 5 * 60; // 5 minutes in seconds
    return payload.exp - currentTime < fiveMinutesInSeconds;
  } catch (error) {
    console.error('Error decoding token for expiration check:', error);
    return true; // If we can't decode it, treat as about to expire
  }
}

/**
 * Calculates time remaining before session expires
 * @param token - JWT token string
 * @returns number of seconds until expiration, or null if invalid
 */
export function getTimeUntilExpiration(token: string): number | null {
  try {
    const payload = JSON.parse(atob(token.split('.')[1]));
    const currentTime = Math.floor(Date.now() / 1000);
    return payload.exp - currentTime;
  } catch (error) {
    console.error('Error decoding token for time calculation:', error);
    return null;
  }
}

/**
 * Gets the expiration time from a JWT token
 * @param token - JWT token string
 * @returns number timestamp of expiration or null if invalid
 */
export function getTokenExpiration(token: string): number | null {
  try {
    const payload = JSON.parse(atob(token.split('.')[1]));
    return payload.exp ? payload.exp * 1000 : null; // Convert to milliseconds
  } catch (error) {
    console.error('Error decoding token:', error);
    return null;
  }
}

/**
 * Gets user ID from a JWT token
 * @param token - JWT token string
 * @returns string user ID or null if invalid
 */
export function getUserIdFromToken(token: string): string | null {
  try {
    const payload = JSON.parse(atob(token.split('.')[1]));
    return payload.sub || null;
  } catch (error) {
    console.error('Error decoding token:', error);
    return null;
  }
}

/**
 * Validates if a token has required claims
 * @param token - JWT token string
 * @returns boolean indicating if token has required claims
 */
export function hasRequiredClaims(token: string): boolean {
  try {
    const payload = JSON.parse(atob(token.split('.')[1]));
    // Basic check for required claims
    return !!payload.sub && !!payload.exp;
  } catch (error) {
    console.error('Error decoding token:', error);
    return false;
  }
}

/**
 * Formats authentication headers with token
 * @param token - JWT token string
 * @returns object with authorization header
 */
export function getAuthHeaders(token: string): Record<string, string> {
  return {
    'Authorization': `Bearer ${token}`,
    'Content-Type': 'application/json',
  };
}