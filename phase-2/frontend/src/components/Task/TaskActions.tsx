import React from 'react';
import Button from '@/components/ui/Button';

interface TaskActionsProps {
  onComplete: () => void;
  onDelete: () => void;
  onEdit: () => void;
  isCompleted: boolean;
}

const TaskActions: React.FC<TaskActionsProps> = ({ onComplete, onDelete, onEdit, isCompleted }) => {
  return (
    <div className="flex space-x-2">
      {!isCompleted && (
        <Button onClick={onComplete} variant="secondary" size="sm">
          Mark Complete
        </Button>
      )}
      <Button onClick={onEdit} variant="primary" size="sm">
        Edit
      </Button>
      <Button onClick={onDelete} variant="danger" size="sm">
        Delete
      </Button>
    </div>
  );
};

export default TaskActions;