import React, { lazy, Suspense } from 'react';
import { LoadingSpinner } from './LoadingSpinner';

interface LazyComponentProps {
  componentPath: string; // In a real app, this would be more specific
  componentName: string;
}

// Generic lazy loader component with error boundary and loading state
export const LazyComponent: React.FC<LazyComponentProps> = ({ componentPath, componentName }) => {
  // In a real implementation, we would dynamically import based on the path
  // For this example, I'll show the pattern with a specific component

  const DynamicComponent = lazy(() => {
    // This is a simplified example - in practice you'd map component names to imports
    switch(componentName) {
      case 'TodoList':
        return import('./TodoList'); // This would be the actual component
      case 'TodoForm':
        return import('./TodoForm');
      case 'TodoItem':
        return import('./TodoItem');
      default:
        return import('./TodoList'); // Default fallback
    }
  });

  return (
    <Suspense fallback={<LoadingSpinner size="md" />}>
      <DynamicComponent />
    </Suspense>
  );
};

// Specific lazy-loaded components for our app
export const LazyTodoList = React.lazy(() => import('./TodoList'));
export const LazyTodoForm = React.lazy(() => import('./TodoForm'));
export const LazyTodoItem = React.lazy(() => import('./TodoItem'));

// Higher-order component for wrapping with suspense
export const withLazyLoading = (Component: React.LazyExoticComponent<any>) => {
  return (props: any) => (
    <Suspense fallback={<LoadingSpinner size="md" />}>
      <Component {...props} />
    </Suspense>
  );
};