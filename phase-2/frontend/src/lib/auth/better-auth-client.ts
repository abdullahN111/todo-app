// Better Auth Client Configuration
// This file sets up the Better Auth client for use in the frontend application

import { createAuthClient } from 'better-auth/client';

export const authClient = createAuthClient({
  baseURL: process.env.NEXT_PUBLIC_BETTER_AUTH_URL || 'http://localhost:8080/api/auth',
  // Additional configuration options can be added here as needed
});

export default authClient;