// Session Persistence Utilities
// Functions for managing session state across browser sessions using Better Auth's built-in mechanisms

/**
 * Initializes session persistence using Better Auth's built-in session management
 * Better Auth automatically handles session persistence via HttpOnly cookies
 */
export function initializeSessionPersistence(): void {
  // Better Auth handles session persistence automatically through HttpOnly cookies
  // This function serves as a placeholder for any additional session persistence setup
  console.log('Session persistence initialized via Better Auth');
}

/**
 * Restores session from persisted state
 * @returns Promise that resolves to session data if available, null otherwise
 */
export async function restoreSession(): Promise<any | null> {
  // In a real implementation, this would interact with Better Auth's session management
  // For now, this is a placeholder that demonstrates the concept
  try {
    // Better Auth client manages session restoration automatically
    // This would typically involve checking for existing session tokens in cookies
    console.log('Restoring session via Better Auth');
    return null; // Session restoration is handled by Better Auth internally
  } catch (error) {
    console.error('Error restoring session:', error);
    return null;
  }
}

/**
 * Persists session data to storage
 * @param sessionData - Session data to persist
 */
export async function persistSession(sessionData: any): Promise<void> {
  // Better Auth handles session persistence automatically
  // This function is a placeholder for any additional persistence needs
  console.log('Persisting session via Better Auth', sessionData);
}

/**
 * Clears all session data from storage
 */
export async function clearSession(): Promise<void> {
  // Better Auth handles session clearing automatically during logout
  // This function is a placeholder for any additional cleanup needs
  console.log('Clearing session data via Better Auth');
}

/**
 * Checks if a session exists in storage
 * @returns Promise that resolves to true if session exists, false otherwise
 */
export async function hasStoredSession(): Promise<boolean> {
  // Better Auth client can check for existing sessions
  // This would typically involve checking for existing session tokens in cookies
  try {
    // In a real implementation, this would use Better Auth's session checking
    console.log('Checking for stored session via Better Auth');
    return false; // Actual check would be done by Better Auth
  } catch (error) {
    console.error('Error checking for stored session:', error);
    return false;
  }
}

/**
 * Gets the last active timestamp from storage
 * @returns timestamp of last activity or null if not available
 */
export function getLastActive(): number | null {
  if (typeof window !== 'undefined') {
    const stored = localStorage.getItem('lastActive');
    if (stored) {
      return parseInt(stored, 10);
    }
  }
  return null;
}

/**
 * Sets the last active timestamp in storage
 * @param timestamp - Timestamp to store
 */
export function setLastActive(timestamp: number): void {
  if (typeof window !== 'undefined') {
    localStorage.setItem('lastActive', timestamp.toString());
  }
}

/**
 * Clears the last active timestamp from storage
 */
export function clearLastActive(): void {
  if (typeof window !== 'undefined') {
    localStorage.removeItem('lastActive');
  }
}