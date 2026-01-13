import React, { useState } from 'react'
import { useTodos } from '@/hooks/useTodos'

interface TodoItemProps {
  id: string
  description: string
  isComplete: boolean
  createdAt: string
}

export const TodoItem: React.FC<TodoItemProps> = ({ id, description, isComplete, createdAt }) => {
  const { toggleComplete, deleteTodo, updateTodo } = useTodos()
  const [isEditing, setIsEditing] = useState(false)
  const [editText, setEditText] = useState(description)

  const handleToggle = async () => {
    await toggleComplete(id)
  }

  const handleDelete = async () => {
    await deleteTodo(id)
  }

  const handleEdit = async () => {
    if (editText.trim()) {
      await updateTodo(id, { description: editText.trim() })
      setIsEditing(false)
    }
  }

  const handleCancel = () => {
    setEditText(description)
    setIsEditing(false)
  }

  return (
    <li className="flex items-center justify-between py-4 px-4 hover:bg-gray-50 rounded-md">
      <div className="flex items-center">
        <input
          type="checkbox"
          checked={isComplete}
          onChange={handleToggle}
          className="h-4 w-4 text-indigo-600 focus:ring-indigo-500 border-gray-300 rounded"
        />
        <div className="ml-3">
          {isEditing ? (
            <input
              type="text"
              value={editText}
              onChange={(e) => setEditText(e.target.value)}
              className="shadow-sm focus:ring-indigo-500 focus:border-indigo-500 block w-full sm:text-sm border-gray-300 rounded-md"
              autoFocus
            />
          ) : (
            <span
              className={`text-sm font-medium ${isComplete ? 'line-through text-gray-500' : 'text-gray-900'}`}
            >
              {description}
            </span>
          )}
        </div>
      </div>
      <div className="flex space-x-2">
        {isEditing ? (
          <>
            <button
              onClick={handleEdit}
              className="inline-flex items-center px-2.5 py-0.5 border border-transparent text-xs font-medium rounded text-green-700 bg-green-100 hover:bg-green-200 focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-green-500"
            >
              Save
            </button>
            <button
              onClick={handleCancel}
              className="inline-flex items-center px-2.5 py-0.5 border border-transparent text-xs font-medium rounded text-gray-700 bg-gray-100 hover:bg-gray-200 focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-gray-500"
            >
              Cancel
            </button>
          </>
        ) : (
          <>
            <button
              onClick={() => setIsEditing(true)}
              className="inline-flex items-center px-2.5 py-0.5 border border-transparent text-xs font-medium rounded text-blue-700 bg-blue-100 hover:bg-blue-200 focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-blue-500"
            >
              Edit
            </button>
            <button
              onClick={handleDelete}
              className="inline-flex items-center px-2.5 py-0.5 border border-transparent text-xs font-medium rounded text-red-700 bg-red-100 hover:bg-red-200 focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-red-500"
            >
              Delete
            </button>
          </>
        )}
      </div>
    </li>
  )
}