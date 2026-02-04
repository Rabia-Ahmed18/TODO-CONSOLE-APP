"use client";

// src/app/lib/api.ts
import { TodoCreate, TodoRead, TodoUpdate } from '../types/todo';
import { TagRead } from '../types/todo';

const API_BASE_URL = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000/api/v1';

// Helper function to get the token from localStorage
const getToken = () => {
  return localStorage.getItem('token');
};

// Helper function to add auth headers to requests
const getAuthHeaders = () => {
  const token = getToken();
  return {
    'Content-Type': 'application/json',
    ...(token ? { 'Authorization': `Bearer ${token}` } : {}),
  };
};

// Helper function to handle API responses
const handleResponse = async (response: Response) => {
  if (!response.ok) {
    const errorData = await response.json().catch(() => ({}));
    throw new Error(errorData.detail || `HTTP error! Status: ${response.status}`);
  }
  return await response.json();
};

// Authentication API functions
export const authApi = {
  // Register a new user
  register: async (email: string, password: string): Promise<any> => {
    const response = await fetch(`${API_BASE_URL}/auth/register`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify({ email, password }),
    });
    if (!response.ok) {
      const errorData = await response.json();
      throw new Error(errorData.detail || 'Registration failed');
    }
    return await response.json();
  },

  // Login user
  login: async (email: string, password: string): Promise<any> => {
    const response = await fetch(`${API_BASE_URL}/auth/login`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify({ email, password }),
    });
    if (!response.ok) {
      const errorData = await response.json();
      throw new Error(errorData.detail || 'Login failed');
    }
    return await response.json();
  },

  // Logout user
  logout: async (): Promise<any> => {
    const response = await fetch(`${API_BASE_URL}/auth/logout`, {
      method: 'POST',
      headers: getAuthHeaders(),
    });
    if (!response.ok) {
      const errorData = await response.json();
      throw new Error(errorData.detail || 'Logout failed');
    }
    return await response.json();
  },
};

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

    const response = await fetch(`${API_BASE_URL}/todos?${params.toString()}`, {
      headers: getAuthHeaders(),
    });
    if (!response.ok) {
      const errorData = await response.json();
      throw new Error(errorData.detail || 'Failed to fetch todos');
    }
    const data = await response.json();
    return data.data;
  },

  // Create a new todo
  createTodo: async (todo: TodoCreate): Promise<TodoRead> => {
    const response = await fetch(`${API_BASE_URL}/todos`, {
      method: 'POST',
      headers: getAuthHeaders(),
      body: JSON.stringify(todo),
    });
    if (!response.ok) {
      const errorData = await response.json();
      throw new Error(errorData.detail || 'Failed to create todo');
    }
    return await response.json();
  },

  // Update a todo
  updateTodo: async (id: number, todo: TodoUpdate): Promise<TodoRead> => {
    const response = await fetch(`${API_BASE_URL}/todos/${id}`, {
      method: 'PUT',
      headers: getAuthHeaders(),
      body: JSON.stringify(todo),
    });
    if (!response.ok) {
      const errorData = await response.json();
      throw new Error(errorData.detail || 'Failed to update todo');
    }
    return await response.json();
  },

  // Toggle todo completion status
  toggleTodo: async (id: number): Promise<TodoRead> => {
    const response = await fetch(`${API_BASE_URL}/todos/${id}/toggle-complete`, {
      method: 'PATCH',
      headers: getAuthHeaders(),
    });
    if (!response.ok) {
      const errorData = await response.json();
      throw new Error(errorData.detail || 'Failed to toggle todo');
    }
    return await response.json();
  },

  // Delete a todo
  deleteTodo: async (id: number): Promise<void> => {
    const response = await fetch(`${API_BASE_URL}/todos/${id}`, {
      method: 'DELETE',
      headers: getAuthHeaders(),
    });
    if (!response.ok) {
      const errorData = await response.json();
      throw new Error(errorData.detail || 'Failed to delete todo');
    }
  },

  // Get all tags
  getTags: async (): Promise<{ data: TagRead[] }> => {
    const response = await fetch(`${API_BASE_URL}/tags`, {
      headers: getAuthHeaders(),
    });
    const responseData = await handleResponse(response);
    // The backend returns an array directly, but we need to wrap it in a data object
    // to match the expected return type
    return { data: responseData };
  },

  // Create a new tag
  createTag: async (name: string): Promise<{ data: TagRead }> => {
    const response = await fetch(`${API_BASE_URL}/tags`, {
      method: 'POST',
      headers: getAuthHeaders(),
      body: JSON.stringify({ name }),
    });
    if (!response.ok) {
      const errorData = await response.json();
      throw new Error(errorData.detail || 'Failed to create tag');
    }
    const responseData = await response.json();
    // The backend returns the tag directly, but we need to wrap it in a data object
    // to match the expected return type
    return { data: responseData };
  },
};