import React from 'react';
import { render, screen, fireEvent, waitFor } from '@testing-library/react';
import { describe, it, expect, vi } from 'vitest';
import { TodoItem } from '@/components/TodoItem';

// Mock the useTodos hook
vi.mock('@/hooks/useTodos', () => ({
  useTodos: vi.fn(() => ({
    toggleComplete: vi.fn(),
    deleteTodo: vi.fn(),
    updateTodo: vi.fn(),
  })),
}));

describe('TodoItem Component', () => {
  const mockTodo = {
    id: '1',
    description: 'Learn Next.js',
    isComplete: false,
    createdAt: '2023-01-01T00:00:00Z',
  };

  it('renders todo item with description and checkbox', () => {
    render(<TodoItem {...mockTodo} />);

    expect(screen.getByText(/learn next\.js/i)).toBeInTheDocument();
    expect(screen.getByRole('checkbox')).toBeInTheDocument();
  });

  it('displays completed todo with strikethrough', () => {
    render(<TodoItem {...mockTodo} isComplete={true} />);

    const todoText = screen.getByText(/learn next\.js/i);
    expect(todoText).toHaveClass('line-through');
  });

  it('has edit and delete buttons', () => {
    render(<TodoItem {...mockTodo} />);

    expect(screen.getByRole('button', { name: /edit/i })).toBeInTheDocument();
    expect(screen.getByRole('button', { name: /delete/i })).toBeInTheDocument();
  });

  it('toggles completion status when checkbox is clicked', async () => {
    const mockToggleComplete = vi.fn();

    vi.mocked(useTodos).mockReturnValue({
      toggleComplete: mockToggleComplete,
      deleteTodo: vi.fn(),
      updateTodo: vi.fn(),
    });

    render(<TodoItem {...mockTodo} />);

    const checkbox = screen.getByRole('checkbox');
    fireEvent.click(checkbox);

    await waitFor(() => {
      expect(mockToggleComplete).toHaveBeenCalledWith(mockTodo.id);
    });
  });

  it('deletes todo when delete button is clicked', async () => {
    const mockDeleteTodo = vi.fn();

    vi.mocked(useTodos).mockReturnValue({
      toggleComplete: vi.fn(),
      deleteTodo: mockDeleteTodo,
      updateTodo: vi.fn(),
    });

    render(<TodoItem {...mockTodo} />);

    const deleteButton = screen.getByRole('button', { name: /delete/i });
    fireEvent.click(deleteButton);

    await waitFor(() => {
      expect(mockDeleteTodo).toHaveBeenCalledWith(mockTodo.id);
    });
  });
});