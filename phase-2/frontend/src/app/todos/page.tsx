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
    return <div className="flex justify-center items-center h-64">Loading tasks...</div>;
  }

  if (!isAuthenticated) {
    return null; // Redirect happens in useEffect
  }

  return (
    <div className="max-w-3xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
      <div className="bg-white shadow overflow-hidden sm:rounded-lg">
        <div className="px-4 py-5 sm:px-6 border-b border-gray-200">
          <h2 className="text-xl leading-6 font-medium text-gray-900">My Tasks</h2>
          <p className="mt-1 text-sm text-gray-500">Manage your todo items</p>
        </div>
        <div className="px-4 py-5 sm:p-6">
          <TaskForm onSubmit={handleAddTask} />
          <div className="mt-8">
            <TaskList
              tasks={tasks}
              onUpdate={handleUpdateTask}
              onDelete={handleDeleteTask}
              onToggleComplete={handleToggleComplete}
            />
          </div>
        </div>
      </div>
    </div>
  );
}