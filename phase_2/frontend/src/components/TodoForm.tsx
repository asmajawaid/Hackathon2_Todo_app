import React, { useState } from 'react'
import { useTodos } from '@/hooks/useTodos'

export const TodoForm: React.FC = () => {
  const { addTodo, state } = useTodos()
  const [input, setInput] = useState('')
  const [error, setError] = useState<string | null>(null)

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault()

    if (!input.trim()) {
      setError('Todo description cannot be empty')
      return
    }

    setError(null)
    await addTodo(input.trim())
    setInput('')
  }

  return (
    <div className="mb-6">
      <form onSubmit={handleSubmit} className="flex">
        <input
          type="text"
          value={input}
          onChange={(e) => setInput(e.target.value)}
          placeholder="Add a new todo..."
          className="flex-grow px-4 py-2 border border-gray-300 rounded-l-md focus:outline-none focus:ring-2 focus:ring-indigo-500 focus:border-indigo-500"
          disabled={state.loading}
        />
        <button
          type="submit"
          disabled={state.loading}
          className="px-4 py-2 bg-indigo-600 text-white rounded-r-md hover:bg-indigo-700 focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-indigo-500 disabled:opacity-50"
        >
          Add
        </button>
      </form>
      {error && (
        <div className="mt-1 text-sm text-red-600">{error}</div>
      )}
    </div>
  )
}