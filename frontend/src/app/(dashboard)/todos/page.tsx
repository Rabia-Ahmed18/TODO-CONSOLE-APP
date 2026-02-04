'use client';

import React, { useState, useEffect } from 'react';
import { useAuth } from '@/app/providers/providers/AuthProvider';
import { todoApi } from '@/lib/api';
import { TodoRead } from '@/types/todo';
import { TodoList } from '../components/TodoList';
import { TodoForm } from '../components/TodoForm';
import { Card, CardContent, CardHeader, CardTitle } from '@/components/ui/card';

const TodoListPage = () => {
  const [todos, setTodos] = useState<TodoRead[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  const { token, isLoading: authIsLoading } = useAuth();

  useEffect(() => {
    if (token) {
      fetchTodos();
    }
  }, [token]);

  const fetchTodos = async () => {
    try {
      setLoading(true);
      const response = await todoApi.getTodos(token);
      setTodos(response);
      setError(null);
    } catch (err: any) {
      setError(err.message || 'Failed to fetch todos');
    } finally {
      setLoading(false);
    }
  };

  const handleAddTodo = async (title: string, description?: string, priority: 'low' | 'medium' | 'high' = 'medium', completed: boolean = false) => {
    try {
      const newTodo = await todoApi.create({
        title,
        description,
        completed,
        priority
      }, token);
      setTodos([newTodo, ...todos]);
    } catch (err: any) {
      setError(err.message || 'Failed to add todo');
    }
  };

  const handleToggleTodo = async (id: number) => {
    try {
      const updatedTodo = await todoApi.toggleCompletion(id, token);
      setTodos(todos.map(todo =>
        todo.id === id ? updatedTodo : todo
      ));
    } catch (err: any) {
      setError(err.message || 'Failed to update todo');
    }
  };

  const handleDeleteTodo = async (id: number) => {
    try {
      await todoApi.delete(id, token);
      setTodos(todos.filter(todo => todo.id !== id));
    } catch (err: any) {
      setError(err.message || 'Failed to delete todo');
    }
  };

  // Show loading state while checking authentication status
  if (authIsLoading || (token && loading)) {
    return (
      <div className="flex items-center justify-center min-h-screen">
        <p>Loading...</p>
      </div>
    );
  }

  if (!token) {
    return (
      <div className="flex items-center justify-center min-h-screen">
        <p>Please log in to access your todos</p>
      </div>
    );
  }

  return (
    <div className="container mx-auto py-8">
      <Card>
        <CardHeader>
          <CardTitle>Your Todo List</CardTitle>
        </CardHeader>
        <CardContent>
          <TodoForm onAddTodo={handleAddTodo} />

          {error && (
            <div className="bg-red-50 border-l-4 border-red-500 p-4 mb-4 text-red-700">
              {error}
            </div>
          )}

          {loading ? (
            <p>Loading todos...</p>
          ) : (
            <TodoList
              todos={todos}
              onToggleTodo={handleToggleTodo}
              onDeleteTodo={handleDeleteTodo}
            />
          )}
        </CardContent>
      </Card>
    </div>
  );
};

export default TodoListPage;