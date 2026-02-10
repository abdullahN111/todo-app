import React, { useState } from 'react';
import Input from '@/components/ui/Input';
import Button from '@/components/ui/Button';

interface TaskFormProps {
  onSubmit: (task: { title: string; description: string; isCompleted: boolean }) => void;
}

const TaskForm: React.FC<TaskFormProps> = ({ onSubmit }) => {
  const [title, setTitle] = useState('');
  const [description, setDescription] = useState('');
  const [isCompleted, setIsCompleted] = useState(false);
  const [errors, setErrors] = useState<Record<string, string>>({});

  const validate = (): boolean => {
    const newErrors: Record<string, string> = {};

    if (!title.trim()) {
      newErrors.title = 'Title is required';
    } else if (title.length < 1 || title.length > 200) {
      newErrors.title = 'Title must be between 1 and 200 characters';
    }

    if (description.length > 1000) {
      newErrors.description = 'Description must be less than 1000 characters';
    }

    setErrors(newErrors);
    return Object.keys(newErrors).length === 0;
  };

  const handleSubmit = (e: React.FormEvent) => {
    e.preventDefault();

    const isValid = validate();
    if (!isValid) return;

    onSubmit({
      title: title.trim(),
      description: description.trim(),
      isCompleted,
    });

    // Reset form
    setTitle('');
    setDescription('');
    setIsCompleted(false);
    setErrors({});
  };

  return (
    <form onSubmit={handleSubmit} className="space-y-5">
      <div>
        <Input
          label="Task Title *"
          id="task-title"
          type="text"
          value={title}
          onChange={(e) => setTitle(e.target.value)}
          placeholder="What needs to be done?"
          error={errors.title}
        />
      </div>
      <div>
        <Input
          label="Description"
          id="task-description"
          type="text"
          value={description}
          onChange={(e) => setDescription(e.target.value)}
          placeholder="Add more details (optional)"
          error={errors.description}
        />
      </div>
      <div className="flex items-center p-3 bg-gray-50 rounded-lg hover:bg-gray-100 transition-colors">
        <input
          type="checkbox"
          id="task-completed"
          checked={isCompleted}
          onChange={(e) => setIsCompleted(e.target.checked)}
          className="h-5 w-5 text-indigo-600 rounded focus:ring-indigo-500 cursor-pointer"
        />
        <label htmlFor="task-completed" className="ml-3 block text-sm text-gray-700 cursor-pointer select-none">
          Mark as completed
        </label>
      </div>
      <div>
        <Button type="submit" variant="primary">
          <span className="flex items-center gap-2">
            <svg className="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M12 6v6m0 0v6m0-6h6m-6 0H6" />
            </svg>
            Add Task
          </span>
        </Button>
      </div>
    </form>
  );
};

export default TaskForm;