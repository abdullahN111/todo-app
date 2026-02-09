/**
 * Type definitions for the Todo application
 */

export interface Task {
  id: string;
  title: string;
  description?: string | null;
  isCompleted: boolean;
  userId: string;
  createdAt: Date;
  updatedAt: Date;
}

export interface ApiResponse<T> {
  data?: T;
  status: number;
  message?: string;
  error?: boolean;
}

export interface ApiError {
  status: number;
  message: string;
  details?: string;
}

export interface TaskFilters {
  isCompleted?: boolean;
  search?: string;
}