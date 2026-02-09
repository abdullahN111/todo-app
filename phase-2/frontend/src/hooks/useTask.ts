import { useState, useEffect } from 'react';
import { Task } from '@/lib/types';
import { taskAPI } from '@/lib/api';

interface UseTaskOptions {
  userId: string;
}

/**
 * Custom hook for managing task operations
 */
export const useTask = ({ userId }: UseTaskOptions) => {
  const [tasks, setTasks] = useState<Task[]>([]);
  const [loading, setLoading] = useState<boolean>(true);
  const [error, setError] = useState<string | null>(null);
  const [isInitialized, setIsInitialized] = useState<boolean>(false);

  /**
   * Fetch all tasks for the user
   */
  const fetchTasks = async (): Promise<void> => {
    try {
      setLoading(true);
      setError(null);
      const response = await taskAPI.getTasks(userId);
      setTasks(response.data);
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Failed to fetch tasks');
      console.error('Error fetching tasks:', err);
    } finally {
      setLoading(false);
      setIsInitialized(true);
    }
  };

  /**
   * Create a new task
   */
  const createTask = async (taskData: Omit<Task, 'id' | 'createdAt' | 'updatedAt'>): Promise<Task | null> => {
    try {
      setError(null);
      const response = await taskAPI.createTask(userId, taskData);
      setTasks(prevTasks => [...prevTasks, response.data]);
      return response.data;
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Failed to create task');
      console.error('Error creating task:', err);
      return null;
    }
  };

  /**
   * Update an existing task
   */
  const updateTask = async (taskId: string, updates: Partial<Task>): Promise<Task | null> => {
    try {
      setError(null);
      const response = await taskAPI.updateTask(userId, taskId, updates);
      setTasks(prevTasks =>
        prevTasks.map(task =>
          task.id === taskId ? response.data : task
        )
      );
      return response.data;
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Failed to update task');
      console.error('Error updating task:', err);
      return null;
    }
  };

  /**
   * Toggle task completion status
   */
  const toggleTaskCompletion = async (taskId: string): Promise<Task | null> => {
    try {
      const task = tasks.find(t => t.id === taskId);
      if (!task) {
        throw new Error(`Task with ID ${taskId} not found`);
      }

      const response = await taskAPI.updateTaskCompletion(userId, taskId, !task.isCompleted);
      setTasks(prevTasks =>
        prevTasks.map(task =>
          task.id === taskId ? response.data : task
        )
      );
      return response.data;
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Failed to toggle task completion');
      console.error('Error toggling task completion:', err);
      return null;
    }
  };

  /**
   * Delete a task
   */
  const deleteTask = async (taskId: string): Promise<boolean> => {
    try {
      setError(null);
      await taskAPI.deleteTask(userId, taskId);
      setTasks(prevTasks => prevTasks.filter(task => task.id !== taskId));
      return true;
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Failed to delete task');
      console.error('Error deleting task:', err);
      return false;
    }
  };

  // Fetch tasks when the hook is initialized with a user ID
  useEffect(() => {
    if (userId) {
      fetchTasks();
    }
  }, [userId]);

  return {
    tasks,
    loading,
    error,
    isInitialized,
    fetchTasks,
    createTask,
    updateTask,
    toggleTaskCompletion,
    deleteTask,
  };
};