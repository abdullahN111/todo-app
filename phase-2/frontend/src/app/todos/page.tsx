'use client';

import { useState, useEffect } from 'react';
import TaskList from '@/components/Task/TaskList';
import TaskForm from '@/components/Task/TaskForm';
import { Task } from '@/lib/types';
import { taskAPI } from '@/lib/api';
import { useAuth } from '@/lib/hooks/use-auth';
import { useRouter } from 'next/navigation';

export default function TodosPage() {
  const [tasks, setTasks] = useState<Task[]>([]);
  const [loading, setLoading] = useState(true);
  const { user, isAuthenticated, isLoading: isAuthLoading } = useAuth();
  const router = useRouter();

  useEffect(() => {
    if (!isAuthLoading && !isAuthenticated) {
      router.push('/login'); // Redirect to login if not authenticated
      return;
    }

    if (isAuthenticated && user) {
      fetchTasks();
    }
  }, [isAuthenticated, isAuthLoading, user, router]);

  const fetchTasks = async () => {
    if (!user) return;

    try {
      setLoading(true);
      const response = await taskAPI.getTasks(user.id);
      setTasks(response.data);
    } catch (error) {
      console.error('Error fetching tasks:', error);
    } finally {
      setLoading(false);
    }
  };

  const handleAddTask = async (newTask: { title: string; description: string; isCompleted: boolean }) => {
    if (!user) return;

    try {
      const createdTask = await taskAPI.createTask(user.id, {
        ...newTask,
        userId: user.id
      });
      setTasks([...tasks, createdTask.data]);
    } catch (error) {
      console.error('Error creating task:', error);
    }
  };

  const handleUpdateTask = async (updatedTask: Task) => {
    if (!user) return;

    try {
      const response = await taskAPI.updateTask(user.id, updatedTask.id, updatedTask);
      setTasks(tasks.map(task => task.id === updatedTask.id ? response.data : task));
    } catch (error) {
      console.error('Error updating task:', error);
    }
  };

  const handleDeleteTask = async (id: string) => {
    if (!user) return;

    try {
      await taskAPI.deleteTask(user.id, id);
      setTasks(tasks.filter(task => task.id !== id));
    } catch (error) {
      console.error('Error deleting task:', error);
    }
  };

  const handleToggleComplete = async (task: Task) => {
    if (!user) return;

    try {
      const response = await taskAPI.updateTaskCompletion(user.id, task.id, !task.isCompleted);
      setTasks(tasks.map(t => t.id === task.id ? response.data : t));
    } catch (error) {
      console.error('Error updating task completion:', error);
    }
  };

  if (isAuthLoading || loading) {
    return (
      <div className="flex flex-col justify-center items-center h-64 space-y-4">
        <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-indigo-600"></div>
        <p className="text-gray-600 font-medium">Loading your tasks...</p>
      </div>
    );
  }

  if (!isAuthenticated) {
    return null; // Redirect happens in useEffect
  }

  return (
    <div className="max-w-4xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
      {/* Header Section */}
      <div className="mb-8">
        <h1 className="text-3xl font-bold text-gray-900 mb-2">My Tasks</h1>
        <p className="text-gray-600">Stay organized and get things done</p>
      </div>

      {/* Task Form Card */}
      <div className="bg-white rounded-2xl shadow-sm border border-gray-100 p-6 mb-8 hover:shadow-md transition-shadow">
        <h3 className="text-lg font-semibold text-gray-800 mb-4 flex items-center gap-2">
          <span className="text-2xl">✏️</span> Add New Task
        </h3>
        <TaskForm onSubmit={handleAddTask} />
      </div>

      {/* Tasks List Card */}
      <div className="bg-white rounded-2xl shadow-sm border border-gray-100 p-6 hover:shadow-md transition-shadow">
        <h3 className="text-lg font-semibold text-gray-800 mb-4 flex items-center gap-2">
          <span className="text-2xl">📋</span> Task List
        </h3>
        <TaskList
          tasks={tasks}
          onUpdate={handleUpdateTask}
          onDelete={handleDeleteTask}
          onToggleComplete={handleToggleComplete}
        />
      </div>
    </div>
  );
}