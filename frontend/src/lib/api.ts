// API service for todo operations
import { TodoCreate, TodoRead, TodoUpdate } from '@/types/todo';

const API_BASE_URL = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000/api/v1';

// Helper function to add auth headers to requests
const getAuthHeaders = (token: string) => {
  return {
    'Content-Type': 'application/json',
    'Authorization': `Bearer ${token}`,
  };
};

// Create a new todo
export const createTodo = async (todoData: TodoCreate, token: string): Promise<TodoRead> => {
  const response = await fetch(`${API_BASE_URL}/todos/`, {
    method: 'POST',
    headers: getAuthHeaders(token),
    body: JSON.stringify(todoData),
  });

  if (!response.ok) {
    const errorData = await response.json().catch(() => ({}));
    throw new Error(errorData.detail || `Failed to create todo: ${response.statusText}`);
  }

  const result = await response.json();
  return result.data.todo;
};

// Get all todos for the current user
export const getTodos = async (token: string): Promise<TodoRead[]> => {
  const response = await fetch(`${API_BASE_URL}/todos/`, {
    headers: getAuthHeaders(token),
  });

  if (!response.ok) {
    const errorData = await response.json().catch(() => ({}));
    throw new Error(errorData.detail || `Failed to fetch todos: ${response.statusText}`);
  }

  const result = await response.json();
  return result.data.todos;
};

// Update a todo
export const updateTodo = async (id: number, todoData: TodoUpdate, token: string): Promise<TodoRead> => {
  const response = await fetch(`${API_BASE_URL}/todos/${id}`, {
    method: 'PUT',
    headers: getAuthHeaders(token),
    body: JSON.stringify(todoData),
  });

  if (!response.ok) {
    const errorData = await response.json().catch(() => ({}));
    throw new Error(errorData.detail || `Failed to update todo: ${response.statusText}`);
  }

  const result = await response.json();
  return result.data.todo;
};

// Delete a todo
export const deleteTodo = async (id: number, token: string): Promise<void> => {
  const response = await fetch(`${API_BASE_URL}/todos/${id}`, {
    method: 'DELETE',
    headers: getAuthHeaders(token),
  });

  if (!response.ok) {
    const errorData = await response.json().catch(() => ({}));
    throw new Error(errorData.detail || `Failed to delete todo: ${response.statusText}`);
  }
};

// Toggle todo completion status
export const toggleTodoCompletion = async (id: number, token: string): Promise<TodoRead> => {
  const response = await fetch(`${API_BASE_URL}/todos/${id}/toggle-complete`, {
    method: 'PATCH',
    headers: getAuthHeaders(token),
  });

  if (!response.ok) {
    const errorData = await response.json().catch(() => ({}));
    throw new Error(errorData.detail || `Failed to toggle todo completion: ${response.statusText}`);
  }

  const result = await response.json();
  return result.data.todo;
};

// Export the API object
export const todoApi = {
  create: createTodo,
  getTodos: getTodos,
  update: updateTodo,
  delete: deleteTodo,
  toggleCompletion: toggleTodoCompletion,
};