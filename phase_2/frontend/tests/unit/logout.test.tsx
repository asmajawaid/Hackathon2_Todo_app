import React from 'react';
import { render, screen, fireEvent, waitFor } from '@testing-library/react';
import { describe, it, expect, vi } from 'vitest';
import { useAuth } from '@/hooks/useAuth';

// Mock the useAuth hook
vi.mock('@/hooks/useAuth', () => ({
  useAuth: vi.fn(() => ({
    logout: vi.fn(),
    isAuthenticated: true,
  })),
}));

// Mock the router
vi.mock('next/navigation', () => ({
  useRouter: vi.fn(() => ({
    push: vi.fn(),
  })),
}));

describe('Logout Functionality', () => {
  it('calls logout function when logout button is clicked', async () => {
    const mockLogout = vi.fn();

    vi.mocked(useAuth).mockReturnValue({
      logout: mockLogout,
      isAuthenticated: true,
      loading: false,
      error: null,
      user: { id: '1', email: 'test@example.com', name: 'Test User' },
    });

    // Mock component that would use the logout functionality
    const LogoutButton = () => {
      const { logout } = useAuth();

      return (
        <button onClick={logout}>Logout</button>
      );
    };

    render(<LogoutButton />);

    const logoutButton = screen.getByRole('button', { name: /logout/i });
    fireEvent.click(logoutButton);

    await waitFor(() => {
      expect(mockLogout).toHaveBeenCalled();
    });
  });
});