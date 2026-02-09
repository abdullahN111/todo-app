# Data Model: JWT Verification (FastAPI Middleware)

## JWT Payload Entity
- **iss**: String (issuer of the token, should match Better Auth issuer)
- **sub**: String (subject - user ID)
- **aud**: String (audience - intended recipient)
- **exp**: Integer (expiration timestamp in seconds since epoch)
- **nbf**: Integer (not before timestamp - when token becomes valid)
- **iat**: Integer (issued at timestamp)
- **jti**: String (JWT ID - unique identifier for the token)
- **user**: Object (user-specific claims like name, email, roles)

**Validation rules**:
- exp must be greater than current time
- nbf must be less than or equal to current time
- iss must match expected Better Auth issuer
- sub (user ID) must be present and non-empty

## User Context Entity
- **id**: String (user identifier from JWT sub field)
- **email**: String (user email address)
- **name**: String (user's full name)
- **roles**: List[String] (user roles/permissions)
- **permissions**: List[String] (specific permissions granted)
- **authenticated_at**: DateTime (timestamp when authentication was validated)

**Validation rules**:
- id must be present and non-empty
- email must be valid email format if present
- authenticated_at must be recent (to prevent replay attacks)

## Authentication State Entity
- **is_authenticated**: Boolean (whether request has valid authentication)
- **user**: User Context (authenticated user information if available)
- **token**: String (raw JWT token string)
- **error**: String (error message if authentication failed)
- **method**: String (authentication method used, e.g., "bearer")

**Validation rules**:
- is_authenticated must be consistent with presence of user object
- error must be present when is_authenticated is False and authentication was attempted
- method must be one of supported authentication methods

## JWT Claims Entity
- **sub**: String (subject - user ID)
- **role**: String (user role)
- **permissions**: List[String] (list of permissions)
- **organization_id**: String (optional - organization context)
- **scopes**: List[String] (list of scopes granted)

**Validation rules**:
- sub must match user ID in User Context
- role must be from predefined list of valid roles
- permissions must be from predefined list of valid permissions
- organization_id must be valid if present