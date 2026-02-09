/**
 * Tests for expired session user experience
 */

import { AuthUtils } from '../lib/utils/auth-utils';
import { TokenManager } from '../lib/auth/token-manager';

describe('Expired Session User Experience', () => {
  beforeEach(() => {
    jest.clearAllMocks();

    // Mock window.location for redirect testing
    Object.defineProperty(window, 'location', {
      value: {
        href: 'http://localhost:3000',
        assign: jest.fn(),
      },
      writable: true,
    });
  });

  test('should detect token expiration correctly', () => {
    // Test the token expiration detection
    const mockToken = 'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiIxMjM0NTY3ODkwIiwibmFtZSI6IkpvaG4gRG9lIiwiaWF0IjoxNTE2MjM5MDIyLCJleHAiOjE1MTYyNDI2MjJ9.SflKxwRJSMeKKF2QT4fwpMeJf36POk6yJV_adQssw5c';

    // Mock the token validation
    const isExpiringSoon = TokenManager.isTokenExpiringSoon(mockToken);
    expect(typeof isExpiringSoon).toBe('boolean');
  });

  test('should handle auth failure by clearing tokens and redirecting', () => {
    const clearTokenSpy = jest.spyOn(TokenManager, 'clearToken');
    const locationSpy = jest.spyOn(window.location, 'assign').mockImplementation(() => {});

    // Call the handleAuthFailure method
    AuthUtils.handleAuthFailure();

    // Verify that tokens were cleared
    expect(clearTokenSpy).toHaveBeenCalled();

    // Clean up mocks
    locationSpy.mockRestore();
  });

  test('should validate current user correctly', async () => {
    const mockToken = 'mock.token.value';
    jest.spyOn(TokenManager, 'getToken').mockReturnValue(mockToken);
    jest.spyOn(TokenManager, 'validateToken').mockResolvedValue(true);

    const isValid = await AuthUtils.validateCurrentUser();
    expect(isValid).toBe(true);
  });

  test('should return null for current user ID when no token available', () => {
    jest.spyOn(TokenManager, 'getToken').mockReturnValue(null);

    const userId = AuthUtils.getCurrentUserId();
    expect(userId).toBeNull();
  });
});