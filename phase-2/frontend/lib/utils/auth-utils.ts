import { TokenManager } from '../auth/token-manager';

export class AuthUtils {
  static decodeTokenPayload(token: string): any {
    return TokenManager.decodeTokenPayload(token);
  }

  static async refreshAuthToken(): Promise<boolean> {
    try {
      const refreshToken = TokenManager.getRefreshToken();
      if (!refreshToken) {
        return false;
      }

      const response = await fetch('/api/auth/refresh', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
          'Authorization': `Bearer ${refreshToken}`
        }
      });

      if (response.ok) {
        const { token, refreshToken: newRefreshToken } = await response.json();
        TokenManager.setToken(token);
        if (newRefreshToken) {
          TokenManager.setRefreshToken(newRefreshToken);
        }
        return true;
      }

      return false;
    } catch (error) {
      console.error('Token refresh error:', error);
      return false;
    }
  }

  static handleAuthFailure(): void {
    // Clear stored tokens
    TokenManager.clearToken();

    // Redirect to login page
    if (typeof window !== 'undefined') {
      window.location.href = '/auth/login';
    }
  }

  static async validateCurrentUser(): Promise<boolean> {
    const token = TokenManager.getToken();
    if (!token) {
      return false;
    }

    const isValid = await TokenManager.validateToken(token);
    if (!isValid) {
      // Token is invalid, clear it
      TokenManager.clearToken();
      return false;
    }

    return true;
  }

  static getCurrentUserId(): string | null {
    const token = TokenManager.getToken();
    if (!token) return null;

    const payload = this.decodeTokenPayload(token);
    return payload?.sub || payload?.userId || null;
  }
}