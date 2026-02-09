import { apiClient } from '../../lib/auth/api-client';
import { AuthUtils } from '../../lib/utils/auth-utils';
import { TaskCreationData, TaskFilter } from '../../lib/auth/types';

interface Task {
  id: string;
  title: string;
  description: string;
  completed: boolean;
  userId: string;
  createdAt: string;
  updatedAt: string;
}

export class TaskService {
  // Get tasks for the authenticated user only
  static async getUserTasks(filter?: TaskFilter): Promise<Task[]> {
    const userId = AuthUtils.getCurrentUserId();
    if (!userId) {
      throw new Error('User not authenticated');
    }

    // Ensure filter.userId matches authenticated user (prevent cross-user access)
    if (filter?.userId && filter.userId !== userId) {
      throw new Error('Unauthorized: Cannot access other user\'s tasks');
    }

    const params = new URLSearchParams();
    params.append('userId', userId); // Force the request to use authenticated user's ID

    if (filter) {
      if (filter.status) params.append('status', filter.status);
      if (filter.searchTerm) params.append('searchTerm', filter.searchTerm);
      if (filter.limit) params.append('limit', filter.limit.toString());
      if (filter.offset) params.append('offset', filter.offset.toString());
    }

    const paramsString = params.toString();

    const response = await apiClient.get<Task[]>(`/api/${userId}/tasks?${paramsString}`);
    return response.data;
  }

  // Get a specific task for the authenticated user
  static async getUserTask(taskId: string): Promise<Task> {
    const userId = AuthUtils.getCurrentUserId();
    if (!userId) {
      throw new Error('User not authenticated');
    }

    const response = await apiClient.get<Task>(`/api/${userId}/tasks/${taskId}`);
    return response.data;
  }

  // Create a task for the authenticated user
  static async createTask(taskData: Partial<Task>): Promise<Task> {
    const userId = AuthUtils.getCurrentUserId();
    if (!userId) {
      throw new Error('User not authenticated');
    }

    // Ensure the task is created for the authenticated user
    const taskPayload = {
      ...taskData,
      userId: userId
    };

    const response = await apiClient.post<Task>(`/api/${userId}/tasks`, taskPayload);
    return response.data;
  }

  // Update a task for the authenticated user
  static async updateTask(taskId: string, taskData: Partial<Task>): Promise<Task> {
    const userId = AuthUtils.getCurrentUserId();
    if (!userId) {
      throw new Error('User not authenticated');
    }

    const response = await apiClient.put<Task>(`/api/${userId}/tasks/${taskId}`, taskData);
    return response.data;
  }

  // Delete a task for the authenticated user
  static async deleteTask(taskId: string): Promise<void> {
    const userId = AuthUtils.getCurrentUserId();
    if (!userId) {
      throw new Error('User not authenticated');
    }

    await apiClient.delete<void>(`/api/${userId}/tasks/${taskId}`);
  }

  // Update task completion status
  static async updateTaskCompletion(taskId: string, completed: boolean): Promise<Task> {
    const userId = AuthUtils.getCurrentUserId();
    if (!userId) {
      throw new Error('User not authenticated');
    }

    const response = await apiClient.patch<Task>(`/api/${userId}/tasks/${taskId}/complete`, {
      is_completed: completed
    });
    return response.data;
  }
}