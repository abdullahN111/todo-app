// Authentication Context Interface
export interface AuthContextType {
  user: User | null;
  token: string | null;
  isAuthenticated: boolean;
  isLoading: boolean;
  login: (credentials: LoginCredentials) => Promise<void>;
  signup: (credentials: SignupCredentials) => Promise<void>;
  logout: () => Promise<void>;
  refreshAuth: () => Promise<boolean>;
}

export interface User {
  id: string;
  email: string;
  username?: string;
  name?: string;
  createdAt?: Date;
  // Additional user properties as needed
}

export interface LoginCredentials {
  email: string;
  password: string;
}

export interface SignupCredentials {
  email: string;
  password: string;
  name: string;
  username?: string;
}

// Token Management Model
export interface TokenStore {
  accessToken: string;
  refreshToken?: string;
  expiryTime: number; // Unix timestamp
  issuedAt: number;   // Unix timestamp
  userId: string;
}

export interface TokenValidationResult {
  isValid: boolean;
  isExpired: boolean;
  needsRefresh: boolean;
  userId?: string;
}

// API Request Context Model
export interface ApiRequestContext {
  url: string;
  method: 'GET' | 'POST' | 'PUT' | 'DELETE' | 'PATCH';
  headers: Record<string, string>;
  body?: any;
  userContext: UserContext;
}

export interface UserContext {
  userId: string;
  userRole: UserRole;
  permissions: string[];
}

export enum UserRole {
  ADMIN = 'admin',
  USER = 'user',
  GUEST = 'guest'
}

// API Client Configuration Model
export interface ApiClientConfig {
  baseUrl: string;
  timeout: number;
  retryAttempts: number;
  retryDelay: number;
  defaultHeaders: Record<string, string>;
  interceptors: InterceptorConfig;
}

export interface InterceptorConfig {
  request: RequestInterceptor[];
  response: ResponseInterceptor[];
}

export type RequestInterceptor = (config: ApiRequestConfig) => ApiRequestConfig | Promise<ApiRequestConfig>;
export type ResponseInterceptor = (response: ApiResponse) => ApiResponse | Promise<ApiResponse>;

export interface ApiRequestConfig {
  url: string;
  method: string;
  headers: Record<string, string>;
  params?: Record<string, any>;
  data?: any;
}

export interface ApiResponse<T = any> {
  data: T;
  status: number;
  statusText: string;
  headers: Record<string, string>;
}

// Error Handling Model
export interface ApiError {
  status: number;
  message: string;
  code: ErrorCode;
  details?: any;
  timestamp: Date;
}

export enum ErrorCode {
  UNAUTHORIZED = 'UNAUTHORIZED',
  TOKEN_EXPIRED = 'TOKEN_EXPIRED',
  SESSION_INVALID = 'SESSION_INVALID',
  NETWORK_ERROR = 'NETWORK_ERROR',
  VALIDATION_ERROR = 'VALIDATION_ERROR'
}

export interface SessionExpiryState {
  isExpiringSoon: boolean;
  secondsUntilExpiry: number;
  hasBeenHandled: boolean;
}

// Task Service Model (with User Scoping)
export interface TaskServiceConfig {
  userId: string; // The authenticated user ID
  apiClient: any; // ApiClient type would be defined elsewhere
}

export interface TaskFilter {
  userId?: string; // Should match authenticated user
  status?: 'active' | 'completed' | 'all';
  searchTerm?: string;
  limit?: number;
  offset?: number;
}

export interface TaskCreationData {
  title: string;
  description?: string;
  completed: boolean;
  userId: string; // Auto-populated from auth context
}