/** @type {import('next').NextConfig} */
const nextConfig = {
  env: {
    NEXT_PUBLIC_API_BASE_URL:
      process.env.NEXT_PUBLIC_API_BASE_URL || 'http://localhost:8000',
    NEXT_PUBLIC_BETTER_AUTH_URL:
      process.env.NEXT_PUBLIC_BETTER_AUTH_URL || 'http://localhost:8080/api/auth',
    NEXT_PUBLIC_BETTER_AUTH_COOKIE_NAME:
      process.env.NEXT_PUBLIC_BETTER_AUTH_COOKIE_NAME || 'auth_token',
  },
};

module.exports = nextConfig;
