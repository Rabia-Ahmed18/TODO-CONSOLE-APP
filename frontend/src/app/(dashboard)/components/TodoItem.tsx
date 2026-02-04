'use client';

import React from 'react';
import { motion } from 'framer-motion';
import { Button } from '@/components/ui/button';
import { Checkbox } from '@/components/ui/checkbox';
import { TrashIcon } from 'lucide-react';
import { taskCompletionVariants, checkboxVariants } from '@/lib/animation-variants';

interface TodoItemProps {
  todo: {
    id: number;
    title: string;
    description?: string;
    completed: boolean;
    priority: 'low' | 'medium' | 'high';
    created_at: string;
  };
  onToggle: (id: number) => void;
  onDelete: (id: number) => void;
}

export const TodoItem: React.FC<TodoItemProps> = ({ todo, onToggle, onDelete }) => {
  // Determine the priority color class
  const priorityClass =
    todo.priority === 'high' ? 'border-l-4 border-red-500' :
    todo.priority === 'medium' ? 'border-l-4 border-yellow-500' :
    'border-l-4 border-green-500';

  return (
    <motion.div
      className={`flex items-start p-4 rounded-lg border bg-[#1E293B] ${priorityClass} ${todo.completed ? 'opacity-60' : 'opacity-100'}`}
      initial="hidden"
      animate={todo.completed ? "complete" : "visible"}
      variants={taskCompletionVariants}
      whileHover={{ y: -2, boxShadow: '0 4px 6px -1px rgba(0, 0, 0, 0.1), 0 2px 4px -2px rgba(0, 0, 0, 0.1)' }}
    >
      <div className="flex items-center mr-4">
        <motion.div
          variants={checkboxVariants}
          whileHover="unchecked"
          whileTap="tap"
        >
          <Checkbox
            checked={todo.completed}
            onCheckedChange={() => onToggle(todo.id)}
            aria-label={`Mark todo "${todo.title}" as ${todo.completed ? 'incomplete' : 'complete'}`}
            className={`data-[state=checked]:bg-[#10B981] ${todo.completed ? 'line-through' : ''}`}
          />
        </motion.div>
      </div>

      <div className="flex-1">
        <h3 className={`text-lg ${todo.completed ? 'line-through text-[#94A3B8]' : 'text-[#F8FAFC]'}`}>
          {todo.title}
        </h3>
        {todo.description && (
          <p className={`mt-1 ${todo.completed ? 'line-through text-[#94A3B8]' : 'text-[#94A3B8]'}`}>
            {todo.description}
          </p>
        )}
        <p className="text-xs text-[#94A3B8] mt-2">
          Created: {new Date(todo.created_at).toLocaleDateString()}
        </p>
        <span className="inline-block mt-2 px-2 py-1 text-xs rounded-full bg-[#334155] text-[#F8FAFC]">
          {todo.priority.charAt(0).toUpperCase() + todo.priority.slice(1)}
        </span>
      </div>

      <div className="ml-4">
        <Button
          variant="ghost"
          size="sm"
          onClick={() => onDelete(todo.id)}
          aria-label={`Delete todo "${todo.title}"`}
          className="text-[#94A3B8] hover:text-red-400"
        >
          <TrashIcon className="h-4 w-4" />
        </Button>
      </div>
    </motion.div>
  );
};