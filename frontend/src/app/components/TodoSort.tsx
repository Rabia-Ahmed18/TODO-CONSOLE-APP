"use client";

// src/app/components/TodoSort.tsx
import React from 'react';

interface TodoSortProps {
  sort: 'date' | 'priority';
  setSort: (sort: 'date' | 'priority') => void;
}

export const TodoSort: React.FC<TodoSortProps> = ({ sort, setSort }) => {
  return (
    <div className="flex space-x-2">
      <button
        className={`px-3 py-1 rounded-md ${
          sort === 'date'
            ? 'bg-green-500 text-white'
            : 'bg-gray-200 text-gray-700 hover:bg-gray-300'
        }`}
        onClick={() => setSort('date')}
      >
        Sort by Date
      </button>
      <button
        className={`px-3 py-1 rounded-md ${
          sort === 'priority'
            ? 'bg-green-500 text-white'
            : 'bg-gray-200 text-gray-700 hover:bg-gray-300'
        }`}
        onClick={() => setSort('priority')}
      >
        Sort by Priority
      </button>
    </div>
  );
};