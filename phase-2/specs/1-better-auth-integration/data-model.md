# Data Model: Better Auth Integration (Frontend)

## User Session Entity
- **sessionId**: String (unique identifier for the session)
- **userId**: String (identifier for the authenticated user)
- **jwtToken**: String (JWT token received from Better Auth)
- **refreshToken**: String (token for refreshing the JWT)
- **expiresAt**: Date (timestamp when the session expires)
- **createdAt**: Date (timestamp when the session was created)
- **isActive**: Boolean (whether the session is currently active)

**Validation rules**:
- jwtToken must be a valid JWT format
- userId must be present and non-empty
- expiresAt must be in the future

**State transitions**:
- Unauthenticated → Authenticating (during login/signup)
- Authenticating → Active (after successful auth)
- Active → Expired (when token expires)
- Active/Expired → Inactive (after logout)

## Authentication State Entity
- **status**: Enum ['unauthenticated', 'authenticating', 'authenticated', 'error'] (current auth status)
- **user**: Object (user profile data from Better Auth)
- **error**: String (error message if status is 'error')
- **isLoading**: Boolean (whether auth operation is in progress)

**Validation rules**:
- status must be one of the defined enum values
- user data must be present when status is 'authenticated'

## JWT Token Entity
- **token**: String (the JWT token string)
- **type**: String ('Bearer') (token type)
- **expiresIn**: Number (seconds until expiration)
- **payload**: Object (decoded JWT payload with claims)

**Validation rules**:
- token must be a valid JWT format
- expiresIn must be a positive number
- payload must contain required claims (sub, exp, etc.)

## User Profile Entity
- **id**: String (unique user identifier)
- **email**: String (user's email address)
- **name**: String (user's display name)
- **createdAt**: Date (when the user account was created)
- **lastLoginAt**: Date (timestamp of last login)

**Validation rules**:
- email must be a valid email format
- id must be unique and non-empty
- createdAt must be in the past