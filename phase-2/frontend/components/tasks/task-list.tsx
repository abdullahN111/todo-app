'use client';

import { useState, useEffect } from 'react';
import { TaskService } from '../../services/tasks/task-service';
import { useAuth } from '../../lib/hooks/use-auth';

interface Task {
  id: string;
  title: string;
  description: string;
  completed: boolean;
  userId: string;
  createdAt: string;
  updatedAt: string;
}

interface TaskListProps {
  userId?: string; // Optional prop to specify user ID, defaults to current user
}

export const TaskList: React.FC<TaskListProps> = ({ userId }) => {
  const [tasks, setTasks] = useState<Task[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);
  const { user } = useAuth();

  useEffect(() => {
    const fetchTasks = async () => {
      try {
        setLoading(true);

        // If userId is provided, use it; otherwise use current user's ID
        const targetUserId = userId || user?.id;

        if (!targetUserId) {
          throw new Error('User not authenticated');
        }

        // Ensure the user can only access their own tasks
        if (userId && userId !== user?.id) {
          throw new Error('Unauthorized: Cannot access other user\'s tasks');
        }

        const userTasks = await TaskService.getUserTasks({ userId: targetUserId });
        setTasks(userTasks);
      } catch (err) {
        setError(err instanceof Error ? err.message : 'Failed to load tasks');
        console.error('Error fetching tasks:', err);
      } finally {
        setLoading(false);
      }
    };

    fetchTasks();
  }, [userId, user?.id]);

  if (loading) {
    return <div className="p-4">Loading tasks...</div>;
  }

  if (error) {
    return <div className="p-4 text-red-600">Error: {error}</div>;
  }

  return (
    <div className="p-4">
      <h2 className="text-xl font-semibold mb-4">Your Tasks</h2>
      {tasks.length === 0 ? (
        <p className="text-gray-500">No tasks found.</p>
      ) : (
        <ul className="space-y-2">
          {tasks.map((task) => (
            <li
              key={task.id}
              className={`p-3 rounded border ${task.completed ? 'bg-green-50' : 'bg-white'}`}
            >
              <div className="flex justify-between items-start">
                <div>
                  <h3 className={`font-medium ${task.completed ? 'line-through text-gray-500' : ''}`}>
                    {task.title}
                  </h3>
                  {task.description && (
                    <p className="text-sm text-gray-600 mt-1">{task.description}</p>
                  )}
                </div>
                <span className={`text-xs px-2 py-1 rounded-full ${
                  task.completed ? 'bg-green-200 text-green-800' : 'bg-yellow-200 text-yellow-800'
                }`}>
                  {task.completed ? 'Completed' : 'Pending'}
                </span>
              </div>
              <div className="text-xs text-gray-400 mt-2">
                Created: {new Date(task.createdAt).toLocaleDateString()}
              </div>
            </li>
          ))}
        </ul>
      )}
    </div>
  );
};