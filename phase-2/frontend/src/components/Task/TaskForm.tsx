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
    <form onSubmit={handleSubmit} className="space-y-4">
      <div>
        <Input
          label="Task Title *"
          id="task-title"
          type="text"
          value={title}
          onChange={(e) => setTitle(e.target.value)}
          placeholder="Enter task title"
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
          placeholder="Enter task description (optional)"
          error={errors.description}
        />
      </div>
      <div className="flex items-center">
        <input
          type="checkbox"
          id="task-completed"
          checked={isCompleted}
          onChange={(e) => setIsCompleted(e.target.checked)}
          className="h-4 w-4 text-indigo-600 rounded"
        />
        <label htmlFor="task-completed" className="ml-2 block text-sm text-gray-900">
          Mark as completed
        </label>
      </div>
      <div>
        <Button type="submit" variant="primary">
          Add Task
        </Button>
      </div>
    </form>
  );
};

export default TaskForm;