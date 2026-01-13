'use client'

import { useState, useEffect } from 'react'
import { apiClient } from '../lib/api-client'

export interface TodoItem {
  id: number
  title: string
  description?: string
  completed: boolean
  user_id: string
  created_at: string
  updated_at: string
}

interface TodoState {
  items: TodoItem[]
  loading: boolean
  error: string | null
  isEmpty: boolean
}

interface UseTodosReturn {
  state: TodoState
  fetchTodos: () => Promise<void>
  addTodo: (title: string, description?: string) => Promise<void>
  updateTodo: (id: number, updates: Partial<TodoItem>) => Promise<void>
  deleteTodo: (id: number) => Promise<void>
  toggleComplete: (id: number) => Promise<void>
}

export function useTodos(): UseTodosReturn {
  const [state, setState] = useState<TodoState>({
    items: [],
    loading: false,
    error: null,
    isEmpty: true,
  })

  const fetchTodos = async () => {
    try {
      setState(prev => ({ ...prev, loading: true, error: null }))

      const response = await apiClient.getTodos()

      if (response.success) {
        setState({
          items: response.data || [],
          loading: false,
          error: null,
          isEmpty: !(response.data && response.data.length > 0),
        })
      } else {
        setState(prev => ({
          ...prev,
          loading: false,
          error: response.error || 'Failed to fetch todos',
        }))
      }
    } catch (err) {
      setState(prev => ({
        ...prev,
        loading: false,
        error: 'An unexpected error occurred while fetching todos',
      }))
    }
  }

  const addTodo = async (title: string, description?: string) => {
    try {
      setState(prev => ({ ...prev, loading: true }))

      const response = await apiClient.createTodo(title, description)

      if (response.success && response.data) {
        setState(prev => ({
          items: [response.data, ...prev.items],
          loading: false,
          error: null,
          isEmpty: false,
        }))
      } else {
        setState(prev => ({
          ...prev,
          loading: false,
          error: response.error || 'Failed to add todo',
        }))
      }
    } catch (err) {
      setState(prev => ({
        ...prev,
        loading: false,
        error: 'An unexpected error occurred while adding todo',
      }))
    }
  }

  const updateTodo = async (id: number, updates: Partial<TodoItem>) => {
    try {
      setState(prev => ({ ...prev, loading: true }))

      const response = await apiClient.updateTodo(id, updates)

      if (response.success && response.data) {
        setState(prev => ({
          items: prev.items.map(todo =>
            todo.id === id ? response.data! : todo
          ),
          loading: false,
          error: null,
          isEmpty: false,
        }))
      } else {
        setState(prev => ({
          ...prev,
          loading: false,
          error: response.error || 'Failed to update todo',
        }))
      }
    } catch (err) {
      setState(prev => ({
        ...prev,
        loading: false,
        error: 'An unexpected error occurred while updating todo',
      }))
    }
  }

  const deleteTodo = async (id: number) => {
    try {
      setState(prev => ({ ...prev, loading: true }))

      const response = await apiClient.deleteTodo(id)

      if (response.success) {
        setState(prev => ({
          items: prev.items.filter(todo => todo.id !== id),
          loading: false,
          error: null,
          isEmpty: prev.items.length <= 1,
        }))
      } else {
        setState(prev => ({
          ...prev,
          loading: false,
          error: response.error || 'Failed to delete todo',
        }))
      }
    } catch (err) {
      setState(prev => ({
        ...prev,
        loading: false,
        error: 'An unexpected error occurred while deleting todo',
      }))
    }
  }

  const toggleComplete = async (id: number) => {
    const todo = state.items.find(item => item.id === id)
    if (todo) {
      await updateTodo(id, { completed: !todo.completed })
    }
  }

  return {
    state,
    fetchTodos,
    addTodo,
    updateTodo,
    deleteTodo,
    toggleComplete,
  }
}