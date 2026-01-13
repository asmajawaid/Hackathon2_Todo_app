import React from 'react'
import { TodoItem } from './TodoItem'
import { LoadingSpinner } from './LoadingSpinner'

interface Todo {
  id: string
  description: string
  isComplete: boolean
  createdAt: string
}

interface TodoListProps {
  todos: Todo[]
  loading: boolean
  error: string | null
}

export const TodoList: React.FC<TodoListProps> = ({ todos, loading, error }) => {
  if (loading && todos.length === 0) {
    return (
      <div className="flex justify-center items-center py-8">
        <LoadingSpinner size="lg" />
      </div>
    )
  }

  if (error) {
    return (
      <div className="rounded-md bg-red-50 p-4 mb-4">
        <div className="text-sm text-red-700">{error}</div>
      </div>
    )
  }

  if (todos.length === 0) {
    return (
      <div className="text-center py-8">
        <p className="text-gray-500">No todos yet. Add one above to get started!</p>
      </div>
    )
  }

  return (
    <ul className="divide-y divide-gray-200 mt-6">
      {todos.map((todo) => (
        <TodoItem
          key={todo.id}
          id={todo.id}
          description={todo.description}
          isComplete={todo.isComplete}
          createdAt={todo.createdAt}
        />
      ))}
    </ul>
  )
}