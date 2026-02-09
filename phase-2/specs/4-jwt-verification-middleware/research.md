# Research: JWT Verification (FastAPI Middleware)

## Decision: FastAPI Middleware Approach for JWT Verification
**Rationale**: Implementing JWT verification as a FastAPI middleware ensures that authentication is handled consistently across all protected routes before reaching the route handlers. This approach centralizes authentication logic and makes it easy to apply to specific routes or globally.

**Alternatives considered**:
- Dependency injection approach (function-level security, but harder to apply globally)
- Decorator-based approach (custom decorators, but more complex maintenance)
- Built-in FastAPI security (limited flexibility for custom JWT validation)

## Decision: python-jose for JWT Processing
**Rationale**: python-jose is a well-maintained, widely-used library specifically designed for JWT operations in Python environments. It provides robust support for JWT validation, decoding, and verification with various cryptographic algorithms.

**Alternatives considered**:
- PyJWT (similar functionality but python-jose has better async support)
- cryptography library directly (too low-level, more complex implementation)
- Authlib (larger library with more features than needed)

## Decision: HS256 Algorithm for Symmetric Signing
**Rationale**: Since the same token is used in both frontend and backend as specified, and Better Auth likely uses symmetric signing, HS256 provides adequate security with simpler key management compared to asymmetric algorithms.

**Alternatives considered**:
- RS256 (asymmetric, more complex key distribution)
- EdDSA (newer algorithm, potentially less compatible)
- ES256 (elliptic curve, good security but more complex)

## Decision: Request State Injection for User Context
**Rationale**: Attaching user context directly to the request state (request.state.user) provides easy access to user information in route handlers without complex dependency injection, while maintaining thread safety in the async context.

**Alternatives considered**:
- Custom dependency with Depends() (more complex but more explicit)
- Global context managers (harder to maintain request isolation)
- Thread-local storage (not suitable for async environments)

## Decision: 401 Unauthorized for All Auth Failures
**Rationale**: Consistent error response codes simplify client-side error handling. Returning 401 for all authentication failures (invalid token, expired token, missing token) provides clear indication of authentication issues.

**Alternatives considered**:
- Different error codes for different failure types (more informative but more complex client handling)
- Custom error responses (non-standard, breaks REST conventions)

## Decision: Environment-Based Secret Configuration
**Rationale**: Reading BETTER_AUTH_SECRET from environment variables follows security best practices and allows for different secrets in different environments without code changes.

**Alternatives considered**:
- Hardcoded secrets (insecure and inflexible)
- Configuration files (potential for committing secrets to version control)
- Secrets management services (overkill for this implementation)

## Decision: Opt-In Route Protection Strategy
**Rationale**: Since the spec indicated specific endpoints should be secured (opt-in approach), implementing protection through explicit dependencies gives fine-grained control over which routes require authentication.

**Alternatives considered**:
- Global middleware for all routes (less flexible, would affect public endpoints)
- Route annotation approach (custom implementation, more complex)