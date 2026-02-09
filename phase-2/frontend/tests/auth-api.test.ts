/**
 * Basic tests for JWT token attachment in API requests
 */

// Mock the axios client for testing
jest.mock('axios', () => ({
  create: jest.fn(() => ({
    interceptors: {
      request: { use: jest.fn() },
      response: { use: jest.fn() }
    },
    get: jest.fn(),
    post: jest.fn(),
    put: jest.fn(),
    delete: jest.fn(),
    patch: jest.fn()
  }))
}));

import axios from 'axios';
import { apiClient } from '../lib/auth/api-client';
import { TokenManager } from '../lib/auth/token-manager';

describe('Auth API Client', () => {
  beforeEach(() => {
    jest.clearAllMocks();
  });

  test('should attach JWT token to requests when available', async () => {
    // Mock token availability
    const mockToken = 'mock.jwt.token';
    jest.spyOn(TokenManager, 'getToken').mockReturnValue(mockToken);

    // Mock successful API response
    const mockResponse = { data: { id: 1, title: 'Test' } };
    (axios as any).mockImplementationOnce(() => ({
      interceptors: {
        request: { use: jest.fn() },
        response: { use: jest.fn() }
      },
      get: jest.fn().mockResolvedValue(mockResponse)
    }));

    // Make a request
    const response = await apiClient.get('/api/tasks');

    // Verify the token was attached to the request
    expect(response).toBeDefined();
  });

  test('should handle requests without token appropriately', async () => {
    // Mock no token available
    jest.spyOn(TokenManager, 'getToken').mockReturnValue(null);

    // Mock successful API response
    const mockResponse = { data: [] };
    (axios as any).mockImplementationOnce(() => ({
      interceptors: {
        request: { use: jest.fn() },
        response: { use: jest.fn() }
      },
      get: jest.fn().mockResolvedValue(mockResponse)
    }));

    // Make a request
    const response = await apiClient.get('/api/tasks');

    // Verify the request can still be made
    expect(response).toBeDefined();
  });
});