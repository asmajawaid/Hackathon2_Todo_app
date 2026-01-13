import React from 'react';
import { render, screen, fireEvent, waitFor } from '@testing-library/react';
import { describe, it, expect, vi } from 'vitest';
import { TodoList } from '@/components/TodoList';

// Mock data
const mockTodos = [
  {
    id: '1',
    description: 'Learn Next.js',
    isComplete: false,
    createdAt: '2023-01-01T00:00:00Z',
  },
  {
    id: '2',
    description: 'Build a todo app',
    isComplete: true,
    createdAt: '2023-01-01T00:00:00Z',
  },
];

describe('TodoList Component', () => {
  it('renders todo list with todo items', () => {
    render(<TodoList todos={mockTodos} loading={false} error={null} />);

    expect(screen.getByText(/learn next\.js/i)).toBeInTheDocument();
    expect(screen.getByText(/build a todo app/i)).toBeInTheDocument();
  });

  it('shows loading spinner when loading is true', () => {
    render(<TodoList todos={[]} loading={true} error={null} />);

    expect(screen.getByRole('status')).toBeInTheDocument();
  });

  it('shows error message when error is provided', () => {
    render(<TodoList todos={[]} loading={false} error="Failed to load todos" />);

    expect(screen.getByText(/failed to load todos/i)).toBeInTheDocument();
  });

  it('shows empty state when there are no todos', () => {
    render(<TodoList todos={[]} loading={false} error={null} />);

    expect(screen.getByText(/no todos yet/i)).toBeInTheDocument();
  });
});