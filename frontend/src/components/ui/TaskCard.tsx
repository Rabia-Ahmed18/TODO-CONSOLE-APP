'use client';

import React from 'react';
import { motion } from 'framer-motion';
import { Checkbox } from './Checkbox';
import { Badge } from './Badge';
import { cardHoverVariants } from '@/lib/animation-variants';

interface TaskCardProps {
  id: number;
  title: string;
  description?: string;
  completed: boolean;
  priority: 'low' | 'medium' | 'high';
  dueDate?: string;
  onToggle: (id: number) => void;
  onEdit: (id: number) => void;
  onDelete: (id: number) => void;
}

export const TaskCard: React.FC<TaskCardProps> = ({
  id,
  title,
  description,
  completed,
  priority,
  dueDate,
  onToggle,
  onEdit,
  onDelete
}) => {
  const priorityColors = {
    high: 'bg-red-500',
    medium: 'bg-blue-500',
    low: 'bg-green-500'
  };

  return (
    <motion.div
      className={`w-full bg-[#1E293B] border border-[#334155] rounded-xl p-4 mb-3 transition-all ${
        completed ? 'opacity-60' : 'opacity-100'
      }`}
      variants={cardHoverVariants}
      whileHover="hover"
      initial="rest"
      animate="rest"
    >
      <div className="flex items-start space-x-3">
        {/* Left-aligned checkbox */}
        <div className="pt-1">
          <Checkbox
            checked={completed}
            onChange={() => onToggle(id)}
            aria-label={completed ? `Unmark ${title} as complete` : `Mark ${title} as complete`}
          />
        </div>

        {/* Center-aligned title and description */}
        <div className="flex-1 min-w-0">
          <div className={`flex items-center ${completed ? 'line-through text-[#94A3B8]' : 'text-[#F8FAFC]'}`}>
            <h3 className="font-medium truncate">{title}</h3>
            {dueDate && (
              <span className="ml-2 text-xs text-[#94A3B8] bg-[#334155]/30 px-2 py-1 rounded">
                {new Date(dueDate).toLocaleDateString()}
              </span>
            )}
          </div>
          
          {description && (
            <p className="text-sm text-[#94A3B8] mt-1 truncate">
              {description}
            </p>
          )}
        </div>

        {/* Right-aligned priority tag */}
        <div className="flex-shrink-0">
          <Badge 
            variant={priority === 'high' ? 'destructive' : priority === 'medium' ? 'default' : 'secondary'}
            className={`${priorityColors[priority]} capitalize`}
          >
            {priority}
          </Badge>
        </div>
      </div>

      {/* Action buttons */}
      <div className="flex justify-end space-x-2 mt-3">
        <button 
          onClick={() => onEdit(id)}
          className="text-[#94A3B8] hover:text-[#F8FAFC] text-sm px-2 py-1 rounded hover:bg-[#334155]/30"
          aria-label={`Edit task ${title}`}
        >
          Edit
        </button>
        <button 
          onClick={() => onDelete(id)}
          className="text-[#94A3B8] hover:text-red-400 text-sm px-2 py-1 rounded hover:bg-red-500/10"
          aria-label={`Delete task ${title}`}
        >
          Delete
        </button>
      </div>
    </motion.div>
  );
};