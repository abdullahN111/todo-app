import React, { useState } from 'react';
import { Task } from '@/lib/types';
import Button from '@/components/ui/Button';

interface TaskItemProps {
  task: Task;
  onUpdate: (task: Task) => void;
  onDelete: (id: string) => void;
  onToggleComplete?: (task: Task) => void;
}

const TaskItem: React.FC<TaskItemProps> = ({ task, onUpdate, onDelete, onToggleComplete }) => {
  const [isEditing, setIsEditing] = useState(false);
  const [editTitle, setEditTitle] = useState(task.title);
  const [editDescription, setEditDescription] = useState(task.description || '');

  const handleToggleComplete = () => {
    if (onToggleComplete) {
      onToggleComplete(task);
    } else {
      onUpdate({
        ...task,
        isCompleted: !task.isCompleted,
      });
    }
  };

  const handleSaveEdit = () => {
    onUpdate({
      ...task,
      title: editTitle,
      description: editDescription,
      updatedAt: new Date(),
    });
    setIsEditing(false);
  };

  const handleCancelEdit = () => {
    setEditTitle(task.title);
    setEditDescription(task.description || '');
    setIsEditing(false);
  };

  return (
    <div className={`border rounded-lg p-4 shadow-sm ${task.isCompleted ? 'bg-green-50' : 'bg-white'}`}>
      {isEditing ? (
        <div className="space-y-3">
          <input
            type="text"
            value={editTitle}
            onChange={(e) => setEditTitle(e.target.value)}
            className="w-full px-3 py-2 border border-gray-300 rounded-md shadow-sm focus:outline-none focus:ring-indigo-500 focus:border-indigo-500"
            placeholder="Task title"
          />
          <textarea
            value={editDescription}
            onChange={(e) => setEditDescription(e.target.value)}
            className="w-full px-3 py-2 border border-gray-300 rounded-md shadow-sm focus:outline-none focus:ring-indigo-500 focus:border-indigo-500"
            placeholder="Task description"
            rows={3}
          />
          <div className="flex space-x-2">
            <Button onClick={handleSaveEdit} variant="primary" size="sm">
              Save
            </Button>
            <Button onClick={handleCancelEdit} variant="ghost" size="sm">
              Cancel
            </Button>
          </div>
        </div>
      ) : (
        <div className="flex items-start justify-between">
          <div className="flex items-start space-x-3">
            <input
              type="checkbox"
              checked={task.isCompleted}
              onChange={handleToggleComplete}
              className="h-4 w-4 text-indigo-600 rounded mt-1"
            />
            <div>
              <h3 className={`text-lg font-medium ${task.isCompleted ? 'line-through text-gray-500' : 'text-gray-900'}`}>
                {task.title}
              </h3>
              {task.description && (
                <p className={`mt-1 ${task.isCompleted ? 'line-through text-gray-500' : 'text-gray-600'}`}>
                  {task.description}
                </p>
              )}
              <div className="mt-2 text-xs text-gray-500">
                Created: {task.createdAt.toLocaleDateString()}
                {task.updatedAt.getTime() !== task.createdAt.getTime() && (
                  <span>, Updated: {task.updatedAt.toLocaleDateString()}</span>
                )}
              </div>
            </div>
          </div>
          <div className="flex space-x-2">
            <Button
              onClick={() => setIsEditing(true)}
              variant="ghost"
              size="sm"
            >
              Edit
            </Button>
            <Button
              onClick={() => onDelete(task.id)}
              variant="danger"
              size="sm"
            >
              Delete
            </Button>
          </div>
        </div>
      )}
    </div>
  );
};

export default TaskItem;