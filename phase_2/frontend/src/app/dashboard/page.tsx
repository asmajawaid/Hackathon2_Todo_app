'use client'

import { useEffect } from 'react'
import { useTodos } from '@/hooks/useTodos'
import { TodoList } from '@/components/TodoList'
import { TodoForm } from '@/components/TodoForm'
import { LoadingSpinner } from '@/components/LoadingSpinner'

export default function DashboardPage() {
  const { state, fetchTodos } = useTodos()

  useEffect(() => {
    fetchTodos()
  }, [fetchTodos])

  if (state.loading && state.items.length === 0) {
    return (
      <div className="flex justify-center items-center h-64">
        <LoadingSpinner size="lg" />
      </div>
    )
  }

  return (
    <div className="max-w-3xl mx-auto">
      <div className="bg-white shadow rounded-lg p-6">
        <TodoForm />
        <TodoList
          todos={state.items}
          loading={state.loading}
          error={state.error}
        />
      </div>
    </div>
  )
}