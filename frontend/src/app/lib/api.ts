// src/app/lib/api.ts
import { TodoCreate, TodoRead, TodoUpdate } from '../types/todo';
import { TagRead } from '../types/todo';

const API_BASE_URL = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000/api/v1';

// Todo API functions
export const todoApi = {
  // Get all todos
  getTodos: async (
    skip: number = 0,
    limit: number = 20,
    status?: 'completed' | 'pending' | 'all',
    priority?: 'Low' | 'Medium' | 'High',
    search?: string,
    sort_by: string = 'created_at',
    sort_order: string = 'desc'
  ): Promise<{ todos: TodoRead[], pagination: any }> => {
    // Build query parameters
    const params = new URLSearchParams({
      skip: skip.toString(),
      limit: limit.toString(),
    });

    if (status && status !== 'all') params.append('status', status);
    if (priority) params.append('priority', priority);
    if (search) params.append('search', search);
    if (sort_by) params.append('sort_by', sort_by);
    if (sort_order) params.append('sort_order', sort_order);

    const response = await fetch(`${API_BASE_URL}/todos?${params.toString()}`);
    if (!response.ok) {
      throw new Error('Failed to fetch todos');
    }
    const data = await response.json();
    return data.data;
  },

  // Create a new todo
  createTodo: async (todo: TodoCreate): Promise<TodoRead> => {
    const response = await fetch(`${API_BASE_URL}/todos`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify(todo),
    });
    if (!response.ok) {
      throw new Error('Failed to create todo');
    }
    return await response.json();
  },

  // Update a todo
  updateTodo: async (id: number, todo: TodoUpdate): Promise<TodoRead> => {
    const response = await fetch(`${API_BASE_URL}/todos/${id}`, {
      method: 'PUT',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify(todo),
    });
    if (!response.ok) {
      throw new Error('Failed to update todo');
    }
    return await response.json();
  },

  // Toggle todo completion status
  toggleTodo: async (id: number): Promise<TodoRead> => {
    const response = await fetch(`${API_BASE_URL}/todos/${id}/toggle`, {
      method: 'PATCH',
      headers: {
        'Content-Type': 'application/json',
      },
    });
    if (!response.ok) {
      throw new Error('Failed to toggle todo');
    }
    return await response.json();
  },

  // Delete a todo
  deleteTodo: async (id: number): Promise<void> => {
    const response = await fetch(`${API_BASE_URL}/todos/${id}`, {
      method: 'DELETE',
    });
    if (!response.ok) {
      throw new Error('Failed to delete todo');
    }
  },

  // Get all tags
  getTags: async (): Promise<{ data: TagRead[] }> => {
    const response = await fetch(`${API_BASE_URL}/tags`);
    if (!response.ok) {
      throw new Error('Failed to fetch tags');
    }
    return await response.json();
  },

  // Create a new tag
  createTag: async (name: string): Promise<{ data: TagRead }> => {
    const response = await fetch(`${API_BASE_URL}/tags`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify({ name }),
    });
    if (!response.ok) {
      throw new Error('Failed to create tag');
    }
    return await response.json();
  },
};