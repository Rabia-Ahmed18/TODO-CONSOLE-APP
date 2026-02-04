// frontend/tests/TodoItem.test.tsx
import React from 'react';
import { render, screen, fireEvent } from '@testing-library/react';
import '@testing-library/jest-dom';
import { TodoItem } from '../src/app/components/TodoItem';
import { TodoRead } from '../src/app/types/todo';

// Mock the useTodos hook
jest.mock('../src/app/hooks/useTodos', () => ({
  useTodos: jest.fn(() => ({
    toggleTodo: jest.fn(),
    deleteTodo: jest.fn(),
    updateTodo: jest.fn(),
  })),
}));

describe('TodoItem Component', () => {
  const mockTodo: TodoRead = {
    id: 1,
    title: 'Test Todo',
    description: 'Test Description',
    completed: false,
    priority: 'medium',
    created_at: '2023-01-01T00:00:00Z',
    updated_at: '2023-01-01T00:00:00Z',
    due_date: '2023-12-31T23:59:59Z',
    tags: [],
  };

  it('renders todo item correctly', () => {
    render(<TodoItem todo={mockTodo} onToggle={jest.fn()} onDelete={jest.fn()} onEdit={jest.fn()} />);
    
    expect(screen.getByText('Test Todo')).toBeInTheDocument();
    expect(screen.getByText('Test Description')).toBeInTheDocument();
    expect(screen.getByText('Medium')).toBeInTheDocument();
  });

  it('displays priority with correct styling', () => {
    render(<TodoItem todo={mockTodo} onToggle={jest.fn()} onDelete={jest.fn()} onEdit={jest.fn()} />);
    
    const priorityElement = screen.getByText('Medium');
    expect(priorityElement).toHaveClass('bg-yellow-100');
  });

  it('calls onToggle when checkbox is clicked', () => {
    const toggleMock = jest.fn();
    render(<TodoItem todo={mockTodo} onToggle={toggleMock} onDelete={jest.fn()} onEdit={jest.fn()} />);
    
    const checkbox = screen.getByRole('checkbox');
    fireEvent.click(checkbox);
    
    expect(toggleMock).toHaveBeenCalledWith(mockTodo.id);
  });

  it('calls onDelete when delete button is clicked', () => {
    const deleteMock = jest.fn();
    render(<TodoItem todo={mockTodo} onToggle={jest.fn()} onDelete={deleteMock} onEdit={jest.fn()} />);
    
    const deleteButton = screen.getByLabelText('Delete');
    fireEvent.click(deleteButton);
    
    expect(deleteMock).toHaveBeenCalledWith(mockTodo.id);
  });
});