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
    <div className={`border-2 rounded-xl p-5 shadow-sm transition-all duration-200 hover:shadow-md ${
      task.isCompleted
        ? 'bg-gradient-to-r from-green-50 to-emerald-50 border-green-200'
        : 'bg-white border-gray-200 hover:border-indigo-200'
    }`}>
      {isEditing ? (
        <div className="space-y-4">
          <input
            type="text"
            value={editTitle}
            onChange={(e) => setEditTitle(e.target.value)}
            className="w-full px-4 py-3 border-2 border-gray-300 rounded-lg shadow-sm focus:outline-none focus:ring-2 focus:ring-indigo-500 focus:border-transparent transition-all"
            placeholder="Task title"
          />
          <textarea
            value={editDescription}
            onChange={(e) => setEditDescription(e.target.value)}
            className="w-full px-4 py-3 border-2 border-gray-300 rounded-lg shadow-sm focus:outline-none focus:ring-2 focus:ring-indigo-500 focus:border-transparent transition-all resize-none"
            placeholder="Task description"
            rows={3}
          />
          <div className="flex space-x-3">
            <Button onClick={handleSaveEdit} variant="primary" size="sm">
              ✓ Save
            </Button>
            <Button onClick={handleCancelEdit} variant="ghost" size="sm">
              ✕ Cancel
            </Button>
          </div>
        </div>
      ) : (
        <div className="flex items-start justify-between gap-4">
          <div className="flex items-start gap-4 flex-1">
            <input
              type="checkbox"
              checked={task.isCompleted}
              onChange={handleToggleComplete}
              className="h-5 w-5 text-indigo-600 rounded-md mt-1 cursor-pointer focus:ring-2 focus:ring-indigo-500 focus:ring-offset-2"
            />
            <div className="flex-1">
              <h3 className={`text-lg font-semibold transition-all ${
                task.isCompleted
                  ? 'line-through text-gray-400'
                  : 'text-gray-900'
              }`}>
                {task.title}
              </h3>
              {task.description && (
                <p className={`mt-2 text-sm leading-relaxed ${
                  task.isCompleted
                    ? 'line-through text-gray-400'
                    : 'text-gray-600'
                }`}>
                  {task.description}
                </p>
              )}
              <div className="mt-3 flex items-center gap-2 text-xs text-gray-500">
                <span className="inline-flex items-center gap-1 px-2 py-1 bg-gray-100 rounded-md">
                  📅 Created: {task.createdAt.toLocaleDateString()}
                </span>
                {task.updatedAt.getTime() !== task.createdAt.getTime() && (
                  <span className="inline-flex items-center gap-1 px-2 py-1 bg-blue-50 text-blue-700 rounded-md">
                    🔄 Updated: {task.updatedAt.toLocaleDateString()}
                  </span>
                )}
              </div>
            </div>
          </div>
          <div className="flex flex-col sm:flex-row gap-2">
            <Button
              onClick={() => setIsEditing(true)}
              variant="ghost"
              size="sm"
            >
              ✏️ Edit
            </Button>
            <Button
              onClick={() => onDelete(task.id)}
              variant="danger"
              size="sm"
            >
              🗑️ Delete
            </Button>
          </div>
        </div>
      )}
    </div>
  );
};

export default TaskItem;