import { Task, TaskFilters } from '@/lib/types';
import { taskAPI } from '@/lib/api';

/**
 * Service layer for task-related business logic
 */
class TaskService {
  /**
   * Get tasks with optional filtering
   */
  async getTasks(userId: string, filters?: TaskFilters): Promise<Task[]> {
    try {
      const response = await taskAPI.getTasks(userId);
      let tasks = response.data;

      // Apply client-side filtering if provided
      if (filters) {
        if (filters.isCompleted !== undefined) {
          tasks = tasks.filter((task: Task) => task.isCompleted === filters.isCompleted);
        }

        if (filters.search) {
          const searchTerm = filters.search.toLowerCase();
          tasks = tasks.filter((task: Task) =>
            task.title.toLowerCase().includes(searchTerm) ||
            (task.description && task.description.toLowerCase().includes(searchTerm))
          );
        }
      }

      return tasks;
    } catch (error) {
      console.error('Error in getTasks service:', error);
      throw error;
    }
  }

  /**
   * Create a new task with validation
   */
  async createTask(userId: string, taskData: Omit<Task, 'id' | 'createdAt' | 'updatedAt'>): Promise<Task> {
    try {
      // Validate task data before sending to API
      this.validateTaskData(taskData);

      const response = await taskAPI.createTask(userId, taskData);
      return response.data;
    } catch (error) {
      console.error('Error in createTask service:', error);
      throw error;
    }
  }

  /**
   * Update an existing task with validation
   */
  async updateTask(userId: string, taskId: string, taskData: Partial<Task>): Promise<Task> {
    try {
      // Validate task data before sending to API
      this.validateTaskData(taskData, true);

      const response = await taskAPI.updateTask(userId, taskId, taskData);
      return response.data;
    } catch (error) {
      console.error('Error in updateTask service:', error);
      throw error;
    }
  }

  /**
   * Delete a task
   */
  async deleteTask(userId: string, taskId: string): Promise<void> {
    try {
      await taskAPI.deleteTask(userId, taskId);
    } catch (error) {
      console.error('Error in deleteTask service:', error);
      throw error;
    }
  }

  /**
   * Toggle task completion status
   */
  async toggleTaskCompletion(userId: string, taskId: string): Promise<Task> {
    try {
      const tasks = await this.getTasks(userId);
      const task = tasks.find(t => t.id === taskId);
      if (!task) {
        throw new Error('Task not found');
      }
      const response = await taskAPI.updateTaskCompletion(userId, taskId, !task.isCompleted);
      return response.data;
    } catch (error) {
      console.error('Error in toggleTaskCompletion service:', error);
      throw error;
    }
  }

  /**
   * Validate task data
   */
  private validateTaskData(taskData: Partial<Task>, isUpdate: boolean = false): void {
    // Validate title if provided
    if (taskData.title !== undefined) {
      if (!taskData.title.trim()) {
        throw new Error('Task title is required');
      }

      if (taskData.title.length < 1 || taskData.title.length > 200) {
        throw new Error('Task title must be between 1 and 200 characters');
      }
    }

    // Validate description if provided
    if (taskData.description !== undefined && taskData.description !== null) {
      if (taskData.description.length > 1000) {
        throw new Error('Task description must be less than 1000 characters');
      }
    }

    // Validate completion status if provided
    if (taskData.isCompleted !== undefined && typeof taskData.isCompleted !== 'boolean') {
      throw new Error('Task completion status must be a boolean');
    }

    // Validate userId if provided
    if (!isUpdate && taskData.userId !== undefined) {
      if (!taskData.userId.trim()) {
        throw new Error('User ID is required');
      }
    }
  }

  /**
   * Count tasks by completion status
   */
  async countTasksByStatus(userId: string): Promise<{ completed: number; pending: number }> {
    try {
      const tasks = await this.getTasks(userId);
      const completed = tasks.filter((task: Task) => task.isCompleted).length;
      const pending = tasks.length - completed;

      return { completed, pending };
    } catch (error) {
      console.error('Error in countTasksByStatus service:', error);
      throw error;
    }
  }

  /**
   * Bulk update tasks (example for future expansion)
   */
  async bulkUpdateTasks(userId: string, taskIds: string[], updates: Partial<Task>): Promise<Task[]> {
    try {
      // Validate updates
      this.validateTaskData(updates, true);

      const updatePromises = taskIds.map(id =>
        taskAPI.updateTask(userId, id, updates)
      );

      const responses = await Promise.all(updatePromises);
      return responses.map(r => r.data);
    } catch (error) {
      console.error('Error in bulkUpdateTasks service:', error);
      throw error;
    }
  }
}

export const taskService = new TaskService();
export default TaskService;