import React from 'react';
import { render, screen, fireEvent, waitFor } from '@testing-library/react';
import { describe, it, expect, vi } from 'vitest';
import { TodoForm } from '@/components/TodoForm';

// Mock the useTodos hook
vi.mock('@/hooks/useTodos', () => ({
  useTodos: vi.fn(() => ({
    addTodo: vi.fn(),
    state: {
      loading: false,
    },
  })),
}));

describe('TodoForm Component', () => {
  it('renders todo form with input and add button', () => {
    render(<TodoForm />);

    expect(screen.getByPlaceholderText(/add a new todo/i)).toBeInTheDocument();
    expect(screen.getByRole('button', { name: /add/i })).toBeInTheDocument();
  });

  it('adds a new todo when form is submitted', async () => {
    const mockAddTodo = vi.fn();

    vi.mocked(useTodos).mockReturnValue({
      addTodo: mockAddTodo,
      state: {
        loading: false,
      },
    });

    render(<TodoForm />);

    const input = screen.getByPlaceholderText(/add a new todo/i);
    const addButton = screen.getByRole('button', { name: /add/i });

    fireEvent.change(input, { target: { value: 'New todo item' } });
    fireEvent.click(addButton);

    await waitFor(() => {
      expect(mockAddTodo).toHaveBeenCalledWith('New todo item');
    });
  });

  it('shows error message when trying to add empty todo', async () => {
    const mockAddTodo = vi.fn();

    vi.mocked(useTodos).mockReturnValue({
      addTodo: mockAddTodo,
      state: {
        loading: false,
      },
    });

    render(<TodoForm />);

    const input = screen.getByPlaceholderText(/add a new todo/i);
    const addButton = screen.getByRole('button', { name: /add/i });

    fireEvent.change(input, { target: { value: '' } });
    fireEvent.click(addButton);

    await waitFor(() => {
      expect(screen.getByText(/todo description cannot be empty/i)).toBeInTheDocument();
    });
  });

  it('disables add button when loading is true', () => {
    vi.mocked(useTodos).mockReturnValue({
      addTodo: vi.fn(),
      state: {
        loading: true,
      },
    });

    render(<TodoForm />);

    const addButton = screen.getByRole('button', { name: /add/i });
    expect(addButton).toBeDisabled();
  });
});