"use client";

// src/app/components/TodoItem.tsx
import React from 'react';
import { TodoRead } from '../types/todo';
import { Priority } from './Priority';
import { Tag } from './Tag';

interface TodoItemProps {
  todo: TodoRead;
  onToggle: (id: number) => void;
  onDelete: (id: number) => void;
  onEdit: (todo: TodoRead) => void;
}

export const TodoItem: React.FC<TodoItemProps> = ({ todo, onToggle, onDelete, onEdit }) => {
  return (
    <div className="border-b border-gray-200 py-4">
      <div className="flex items-center justify-between">
        <div className="flex items-center">
          <input
            type="checkbox"
            checked={todo.completed}
            onChange={() => onToggle(todo.id)}
            className="h-5 w-5 text-blue-600 rounded"
          />
          <div className="ml-3">
            <p className={`text-lg ${todo.completed ? 'line-through text-gray-500' : 'text-gray-900'}`}>
              {todo.title}
            </p>
            {todo.description && (
              <p className="text-gray-600 mt-1">{todo.description}</p>
            )}
            <div className="mt-2 flex items-center space-x-2 flex-wrap gap-1">
              <Priority priority={todo.priority} size="sm" />
              {todo.due_date && (
                <span className="text-xs text-gray-500">
                  Due: {new Date(todo.due_date).toLocaleDateString()}
                </span>
              )}
              {todo.tags && todo.tags.length > 0 && (
                <div className="flex flex-wrap gap-1">
                  {todo.tags.map(tag => (
                    <Tag key={tag.id} name={tag.name} />
                  ))}
                </div>
              )}
            </div>
          </div>
        </div>
        <div className="flex space-x-2">
          <button
            onClick={() => onEdit(todo)}
            className="text-blue-600 hover:text-blue-800"
          >
            Edit
          </button>
          <button
            onClick={() => onDelete(todo.id)}
            className="text-red-600 hover:text-red-800"
          >
            Delete
          </button>
        </div>
      </div>
    </div>
  );
};