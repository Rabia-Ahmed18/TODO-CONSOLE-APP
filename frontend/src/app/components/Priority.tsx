"use client";

// src/app/components/Priority.tsx
import React from 'react';

interface PriorityProps {
  priority: 'low' | 'medium' | 'high';
  size?: 'sm' | 'md' | 'lg';
}

export const Priority: React.FC<PriorityProps> = ({ priority, size = 'md' }) => {
  const getPriorityStyles = () => {
    const baseClasses = "inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-medium";

    switch (priority) {
      case 'high':
        return `${baseClasses} bg-red-100 text-red-800`;
      case 'medium':
        return `${baseClasses} bg-yellow-100 text-yellow-800`;
      case 'low':
        return `${baseClasses} bg-green-100 text-green-800`;
      default:
        return `${baseClasses} bg-gray-100 text-gray-800`;
    }
  };

  const sizeClasses = {
    sm: 'text-xs px-1.5 py-0.5',
    md: 'text-xs px-2.5 py-0.5',
    lg: 'text-sm px-3 py-1'
  };

  return (
    <span className={`${getPriorityStyles()} ${sizeClasses[size]}`}>
      {priority.charAt(0).toUpperCase() + priority.slice(1)}
    </span>
  );
};