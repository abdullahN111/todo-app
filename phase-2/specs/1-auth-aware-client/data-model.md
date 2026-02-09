# Data Model: Frontend Auth-Aware API Client

## Authentication State Model

### Authentication Context Interface
```typescript
interface AuthContextType {
  user: User | null;
  token: string | null;
  isAuthenticated: boolean;
  isLoading: boolean;
  login: (credentials: LoginCredentials) => Promise<void>;
  logout: () => Promise<void>;
  refreshAuth: () => Promise<boolean>;
}

interface User {
  id: string;
  email: string;
  name?: string;
  createdAt: Date;
  // Additional user properties as needed
}

interface LoginCredentials {
  email: string;
  password: string;
}
```

### Token Management Model
```typescript
interface TokenStore {
  accessToken: string;
  refreshToken?: string;
  expiryTime: number; // Unix timestamp
  issuedAt: number;   // Unix timestamp
  userId: string;
}

interface TokenValidationResult {
  isValid: boolean;
  isExpired: boolean;
  needsRefresh: boolean;
  userId?: string;
}
```

### API Request Context Model
```typescript
interface ApiRequestContext {
  url: string;
  method: 'GET' | 'POST' | 'PUT' | 'DELETE' | 'PATCH';
  headers: Record<string, string>;
  body?: any;
  userContext: UserContext;
}

interface UserContext {
  userId: string;
  userRole: UserRole;
  permissions: string[];
}

enum UserRole {
  ADMIN = 'admin',
  USER = 'user',
  GUEST = 'guest'
}
```

## API Client Configuration Model
```typescript
interface ApiClientConfig {
  baseUrl: string;
  timeout: number;
  retryAttempts: number;
  retryDelay: number;
  defaultHeaders: Record<string, string>;
  interceptors: InterceptorConfig;
}

interface InterceptorConfig {
  request: RequestInterceptor[];
  response: ResponseInterceptor[];
}

type RequestInterceptor = (config: ApiRequestConfig) => ApiRequestConfig | Promise<ApiRequestConfig>;
type ResponseInterceptor = (response: ApiResponse) => ApiResponse | Promise<ApiResponse>;

interface ApiRequestConfig {
  url: string;
  method: string;
  headers: Record<string, string>;
  params?: Record<string, any>;
  data?: any;
}

interface ApiResponse<T = any> {
  data: T;
  status: number;
  statusText: string;
  headers: Record<string, string>;
}
```

## Error Handling Model
```typescript
interface ApiError {
  status: number;
  message: string;
  code: ErrorCode;
  details?: any;
  timestamp: Date;
}

enum ErrorCode {
  UNAUTHORIZED = 'UNAUTHORIZED',
  TOKEN_EXPIRED = 'TOKEN_EXPIRED',
  SESSION_INVALID = 'SESSION_INVALID',
  NETWORK_ERROR = 'NETWORK_ERROR',
  VALIDATION_ERROR = 'VALIDATION_ERROR'
}

interface SessionExpiryState {
  isExpiringSoon: boolean;
  secondsUntilExpiry: number;
  hasBeenHandled: boolean;
}
```

## Task Service Model (with User Scoping)
```typescript
interface TaskServiceConfig {
  userId: string; // The authenticated user ID
  apiClient: ApiClient;
}

interface TaskFilter {
  userId?: string; // Should match authenticated user
  status?: 'active' | 'completed' | 'all';
  searchTerm?: string;
  limit?: number;
  offset?: number;
}

interface TaskCreationData {
  title: string;
  description?: string;
  completed: boolean;
  userId: string; // Auto-populated from auth context
}
```

## Security Considerations

### Token Storage Security
- Tokens should be stored with appropriate security measures based on sensitivity
- HttpOnly cookies preferred for maximum security
- If stored in browser storage, implement additional XSS protections
- Encrypt sensitive tokens when stored client-side

### User Isolation Enforcement
- All API requests should include user context verification
- Frontend should validate user ownership before displaying data
- UI components should be designed to prevent cross-user data exposure
- Implement runtime checks to ensure data isolation

### Request Integrity
- All authenticated requests must include proper authorization headers
- Implement request signing or additional verification for sensitive operations
- Validate response authenticity before processing
- Implement proper CSRF protection where applicable