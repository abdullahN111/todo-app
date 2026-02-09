import axios from 'axios';
import { TokenManager } from './auth/token-manager';

// Get base URL from environment variable
const API_BASE_URL = process.env.NEXT_PUBLIC_API_BASE_URL || 'http://localhost:8000';

// Create axios instance with base configuration
const apiClient = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

// Request interceptor to add JWT token to requests
apiClient.interceptors.request.use(
  (config) => {
    const token = TokenManager.getToken();
    if (token) {
      config.headers.Authorization = `Bearer ${token}`;
    }
    return config;
  },
  (error) => {
    return Promise.reject(error);
  }
);

// Response interceptor to handle 401 errors globally
apiClient.interceptors.response.use(
  (response) => response,
  (error) => {
    if (error.response?.status === 401) {
      // Clear token using TokenManager
      TokenManager.clearToken();
      // Don't redirect here - let the auth provider handle it
      // to avoid redirect loops
    }
    return Promise.reject(error);
  }
);

// Helper to convert frontend task format to backend format
const toBackendTask = (task: any) => ({
  title: task.title,
  description: task.description || null,
  is_completed: task.isCompleted ?? false,
  user_id: task.userId
});

// Helper to convert backend task format to frontend format
const toFrontendTask = (task: any) => ({
  id: task.id,
  title: task.title,
  description: task.description,
  isCompleted: task.is_completed,
  userId: task.user_id,
  createdAt: new Date(task.created_at),
  updatedAt: new Date(task.updated_at)
});

// API functions
export const authAPI = {
  login: (email: string, password: string) =>
    apiClient.post('/auth/login', { email, password }),

  register: (username: string, email: string, password: string) =>
    apiClient.post('/auth/register', { username, email, password }),

  getMe: () =>
    apiClient.get('/auth/me'),
};

export const taskAPI = {
  getTasks: async (userId: string) => {
    const response = await apiClient.get(`/api/${userId}/tasks`);
    return {
      data: response.data.map(toFrontendTask)
    };
  },

  createTask: async (userId: string, taskData: any) => {
    const response = await apiClient.post(`/api/${userId}/tasks`, toBackendTask({ ...taskData, userId }));
    return {
      data: toFrontendTask(response.data)
    };
  },

  updateTask: async (userId: string, taskId: string, taskData: any) => {
    const response = await apiClient.put(`/api/${userId}/${taskId}`, toBackendTask(taskData));
    return {
      data: toFrontendTask(response.data)
    };
  },

  deleteTask: async (userId: string, taskId: string) => {
    await apiClient.delete(`/api/${userId}/${taskId}`);
  },

  updateTaskCompletion: async (userId: string, taskId: string, isCompleted: boolean) => {
    const response = await apiClient.patch(`/api/${userId}/${taskId}/complete`, {}, {
      params: { is_completed: isCompleted }
    });
    return {
      data: toFrontendTask(response.data)
    };
  },
};

export default apiClient;