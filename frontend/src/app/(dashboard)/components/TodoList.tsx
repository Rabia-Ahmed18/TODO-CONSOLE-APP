'use client';

import React from 'react';
import { motion } from 'framer-motion';
import { TodoItem } from './TodoItem';
import { TodoRead } from '@/types/todo';
import { listContainerVariants, listItemVariants } from '@/lib/animation-variants';
import { AnimatedEmptyState } from '@/components/ui/AnimatedEmptyState';

interface TodoListProps {
  todos: TodoRead[];
  onToggleTodo: (id: number) => void;
  onDeleteTodo: (id: number) => void;
}

export const TodoList: React.FC<TodoListProps> = ({ todos, onToggleTodo, onDeleteTodo }) => {
  if (todos.length === 0) {
    return <AnimatedEmptyState />;
  }

  return (
    <motion.div
      className="space-y-4"
      variants={listContainerVariants}
      initial="hidden"
      animate="visible"
    >
      {todos.map((todo) => (
        <motion.div
          key={todo.id}
          variants={listItemVariants}
        >
          <TodoItem
            todo={todo}
            onToggle={onToggleTodo}
            onDelete={onDeleteTodo}
          />
        </motion.div>
      ))}
    </motion.div>
  );
};