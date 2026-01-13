import React from 'react';
import { render, screen, fireEvent, waitFor } from '@testing-library/react';
import { describe, it, expect, vi } from 'vitest';
import DashboardPage from '@/app/dashboard/page';

// Mock the useTodos hook
vi.mock('@/hooks/useTodos', () => ({
  useTodos: vi.fn(() => ({
    state: {
      items: [
        {
          id: '1',
          description: 'Test todo',
          isComplete: false,
          createdAt: '2023-01-01T00:00:00Z',
        }
      ],
      loading: false,
      error: null,
      isEmpty: false,
    },
    fetchTodos: vi.fn(),
  })),
}));

// Mock the AuthGuard component
vi.mock('@/components/AuthGuard', () => ({
  AuthGuard: ({ children }: { children: React.ReactNode }) => <div>{children}</div>,
}));

describe('Dashboard Page', () => {
  it('renders dashboard with todo list and form', async () => {
    render(<DashboardPage />);

    // Wait for potential async operations
    await waitFor(() => {
      expect(screen.getByText(/add a new todo/i)).toBeInTheDocument();
      expect(screen.getByText(/test todo/i)).toBeInTheDocument();
    });
  });

  it('displays loading state when todos are loading', () => {
    vi.mocked(useTodos).mockReturnValue({
      state: {
        items: [],
        loading: true,
        error: null,
        isEmpty: true,
      },
      fetchTodos: vi.fn(),
    });

    render(<DashboardPage />);

    expect(screen.getByRole('status')).toBeInTheDocument();
  });
});