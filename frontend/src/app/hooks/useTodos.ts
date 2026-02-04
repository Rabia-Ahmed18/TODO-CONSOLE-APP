"use client";

// src/app/hooks/useTodos.ts
import { useState, useEffect } from 'react';
import { TodoRead, TodoCreate, TodoUpdate } from '../types/todo';
import { todoApi } from '../lib/api';

export const useTodos = () => {
  const [todos, setTodos] = useState<TodoRead[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);
  const [filter, setFilter] = useState<'all' | 'active' | 'completed'>('all');
  const [sort, setSort] = useState<'date' | 'priority'>('date');
  const [searchTerm, setSearchTerm] = useState('');
  const [pagination, setPagination] = useState({
    page: 1,
    limit: 10,
    total: 0,
    total_pages: 0,
    has_next: false,
    has_prev: false
  });

  // Fetch todos from API
  useEffect(() => {
    const fetchTodos = async () => {
      try {
        setLoading(true);
        // Use the API with search, filter, and sort parameters
        const response = await todoApi.getTodos(
          (pagination.page - 1) * pagination.limit, // skip
          pagination.limit, // limit
          filter === 'all' ? undefined : filter === 'active' ? 'pending' : filter, // status
          undefined, // priority
          searchTerm, // search
          sort === 'date' ? 'created_at' : 'priority', // sort_by
          'desc' // sort_order
        );

        setTodos(response.todos);
        setPagination(response.pagination);
        setError(null);
      } catch (err) {
        setError(err instanceof Error ? err.message : 'Failed to fetch todos');
        console.error('Error fetching todos:', err);
      } finally {
        setLoading(false);
      }
    };

    // Debounce the API call to avoid too many requests
    const timeoutId = setTimeout(fetchTodos, 300);
    return () => clearTimeout(timeoutId);
  }, [filter, sort, searchTerm, pagination.page, pagination.limit]);

  // Add a new todo
  const addTodo = async (todoData: TodoCreate) => {
    try {
      const newTodo = await todoApi.createTodo(todoData);
      setTodos([newTodo, ...todos]);
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Failed to add todo');
      console.error('Error adding todo:', err);
    }
  };

  // Update an existing todo
  const updateTodo = async (id: number, todoData: TodoUpdate) => {
    try {
      const updatedTodo = await todoApi.updateTodo(id, todoData);
      setTodos(todos.map(todo => (todo.id === id ? updatedTodo : todo)));
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Failed to update todo');
      console.error('Error updating todo:', err);
    }
  };

  // Toggle todo completion status
  const toggleTodo = async (id: number) => {
    try {
      const updatedTodo = await todoApi.toggleTodo(id);
      setTodos(todos.map(todo => (todo.id === id ? updatedTodo : todo)));
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Failed to toggle todo');
      console.error('Error toggling todo:', err);
    }
  };

  // Delete a todo
  const deleteTodo = async (id: number) => {
    try {
      await todoApi.deleteTodo(id);
      setTodos(todos.filter(todo => todo.id !== id));
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Failed to delete todo');
      console.error('Error deleting todo:', err);
    }
  };

  return {
    todos,
    loading,
    error,
    addTodo,
    updateTodo,
    toggleTodo,
    deleteTodo,
    filter,
    setFilter,
    sort,
    setSort,
    searchTerm,
    setSearchTerm,
    pagination,
    setPagination
  };
};