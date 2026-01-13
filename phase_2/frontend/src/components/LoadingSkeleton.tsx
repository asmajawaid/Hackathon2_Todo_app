import React from 'react'

interface LoadingSkeletonProps {
  className?: string
  count?: number
}

export const LoadingSkeleton: React.FC<LoadingSkeletonProps> = ({
  className = '',
  count = 1
}) => {
  const skeletons = Array.from({ length: count }, (_, index) => (
    <div
      key={index}
      className={`animate-pulse bg-gray-200 rounded-md ${className}`}
    />
  ))

  return <>{skeletons}</>
}

// Specific skeleton for todo items
export const TodoItemSkeleton: React.FC = () => {
  return (
    <div className="flex items-center justify-between py-4 px-4 rounded-md bg-gray-50">
      <div className="flex items-center space-x-3">
        <div className="h-5 w-5 rounded bg-gray-200 animate-pulse"></div>
        <div className="h-4 w-48 bg-gray-200 rounded animate-pulse"></div>
      </div>
      <div className="flex space-x-2">
        <div className="h-6 w-12 bg-gray-200 rounded animate-pulse"></div>
        <div className="h-6 w-12 bg-gray-200 rounded animate-pulse"></div>
      </div>
    </div>
  )
}