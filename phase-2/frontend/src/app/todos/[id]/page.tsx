'use client';

import { useParams } from 'next/navigation';
import { useState, useEffect } from 'react';
import { Task } from '@/lib/types';

export default function TodoDetailPage() {
  const { id } = useParams();
  const [task, setTask] = useState<Task | null>(null);
  const [loading, setLoading] = useState(true);

  // In a real app, you would fetch the specific task from your API
  useEffect(() => {
    // Simulate API call
    setTimeout(() => {
      setTask({
        id: id as string,
        title: 'Sample Task Detail',
        description: 'This is a detailed view of a sample task',
        isCompleted: false,
        userId: 'user1',
        createdAt: new Date(),
        updatedAt: new Date(),
      });
      setLoading(false);
    }, 500);
  }, [id]);

  if (loading) {
    return <div className="flex justify-center items-center h-64">Loading task...</div>;
  }

  if (!task) {
    return <div className="flex justify-center items-center h-64">Task not found</div>;
  }

  return (
    <div className="max-w-3xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
      <div className="bg-white shadow overflow-hidden sm:rounded-lg">
        <div className="px-4 py-5 sm:px-6 border-b border-gray-200">
          <h2 className="text-xl leading-6 font-medium text-gray-900">{task.title}</h2>
        </div>
        <div className="px-4 py-5 sm:p-6">
          <div className="mb-4">
            <h3 className="text-lg font-medium text-gray-900">Details</h3>
            <p className="mt-2 text-gray-600">{task.description}</p>
          </div>
          <div className="mb-4">
            <h3 className="text-lg font-medium text-gray-900">Status</h3>
            <p className="mt-2 text-gray-600">
              {task.isCompleted ? 'Completed' : 'Pending'}
            </p>
          </div>
          <div className="flex space-x-4">
            <button className="px-4 py-2 bg-blue-600 text-white rounded-md hover:bg-blue-700 focus:outline-none focus:ring-2 focus:ring-blue-500">
              Edit Task
            </button>
            <button className="px-4 py-2 bg-red-600 text-white rounded-md hover:bg-red-700 focus:outline-none focus:ring-2 focus:ring-red-500">
              Delete Task
            </button>
          </div>
        </div>
      </div>
    </div>
  );
}