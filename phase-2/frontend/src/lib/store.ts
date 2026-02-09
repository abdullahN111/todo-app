import { Task } from '@/lib/types';

// Simple in-memory store for client-side state management
class TaskStore {
  private tasks: Task[] = [];
  private listeners: Array<() => void> = [];

  /**
   * Subscribe to store changes
   */
  subscribe(listener: () => void): () => void {
    this.listeners.push(listener);
    return () => {
      this.listeners = this.listeners.filter(l => l !== listener);
    };
  }

  /**
   * Notify all listeners of changes
   */
  private notify(): void {
    this.listeners.forEach(listener => listener());
  }

  /**
   * Get all tasks
   */
  getTasks(): Task[] {
    return [...this.tasks]; // Return a copy to prevent direct mutation
  }

  /**
   * Get a task by ID
   */
  getTask(id: string): Task | undefined {
    return this.tasks.find(task => task.id === id);
  }

  /**
   * Add a new task
   */
  addTask(task: Task): void {
    this.tasks.push(task);
    this.notify();
  }

  /**
   * Update an existing task
   */
  updateTask(id: string, updates: Partial<Task>): void {
    const index = this.tasks.findIndex(task => task.id === id);
    if (index !== -1) {
      this.tasks[index] = { ...this.tasks[index], ...updates, updatedAt: new Date() };
      this.notify();
    }
  }

  /**
   * Remove a task
   */
  removeTask(id: string): void {
    this.tasks = this.tasks.filter(task => task.id !== id);
    this.notify();
  }

  /**
   * Set multiple tasks at once
   */
  setTasks(tasks: Task[]): void {
    this.tasks = [...tasks];
    this.notify();
  }

  /**
   * Get tasks by user ID
   */
  getTasksByUser(userId: string): Task[] {
    return this.tasks.filter(task => task.userId === userId);
  }

  /**
   * Get completed tasks for a user
   */
  getCompletedTasksByUser(userId: string): Task[] {
    return this.tasks.filter(task => task.userId === userId && task.isCompleted);
  }

  /**
   * Get pending tasks for a user
   */
  getPendingTasksByUser(userId: string): Task[] {
    return this.tasks.filter(task => task.userId === userId && !task.isCompleted);
  }

  /**
   * Clear all tasks
   */
  clearTasks(): void {
    this.tasks = [];
    this.notify();
  }
}

// Create a singleton instance of the store
export const taskStore = new TaskStore();

// Export types for the store
export type { TaskStore };