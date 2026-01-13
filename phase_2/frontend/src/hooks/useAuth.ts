'use client'

import { createAuthClient } from 'better-auth/client';
import { useRouter } from 'next/navigation'

// Create the auth client
const authClient = createAuthClient({
  baseURL: process.env.NEXT_PUBLIC_API_BASE_URL || 'http://localhost:8000',
  fetchOptions: { credentials: 'include' },
});

// Re-export the Better Auth hook with our custom implementation
export function useAuth() {
  const router = useRouter()

  const login = async (email: string, password: string) => {
    try {
      const result = await authClient.signIn.credentials({
        email,
        password,
        redirect: false,
      })

      if (result?.response?.ok) {
        router.push('/dashboard')
        router.refresh()
        return { success: true }
      } else {
        return { success: false, error: result?.error?.message || 'Login failed' }
      }
    } catch (error) {
      console.error('Login error:', error)
      return { success: false, error: 'An unexpected error occurred' }
    }
  }

  const logout = async () => {
    try {
      await authClient.signOut()
      router.push('/(auth)/login')
    } catch (error) {
      console.error('Logout error:', error)
    }
  }

  // For getting user info, we can call the session endpoint
  const getUser = async () => {
    try {
      const response = await authClient.getSession();
      return response?.data?.user || null;
    } catch (error) {
      console.error('Get user error:', error);
      return null;
    }
  }

  return {
    login,
    logout,
    getUser,
    loading: false, // We'll implement loading state as needed
    error: null,
    isAuthenticated: async () => {
      const user = await getUser();
      return !!user;
    },
    checkAuthStatus: async () => {
      return await getUser();
    }
  }
}