# Todo Frontend Application

A Next.js frontend application for managing todos with JWT authentication and responsive design, connecting to a FastAPI backend with Neon PostgreSQL database.

## Features

- User authentication with JWT tokens (signup/login/logout)
- Todo management (create, read, update, delete with full CRUD operations)
- Responsive design for all device sizes
- Accessible UI with proper ARIA attributes
- Loading states and comprehensive error handling
- Real-time updates and optimistic UI updates
- User dashboard with personalized todo views

## Tech Stack

- Next.js 16+ with App Router
- React 18
- TypeScript
- Tailwind CSS
- Better Auth for authentication
- SWR for data fetching and caching
- Zod for schema validation

## Getting Started

### Prerequisites

- Node.js 18+
- npm or yarn
- Backend API server running (FastAPI on port 8000)

### Installation

1. Install dependencies:
```bash
npm install
```

2. Create a `.env.local` file in the root of the frontend directory:
```bash
NEXT_PUBLIC_API_BASE_URL=http://localhost:8000
NEXTAUTH_SECRET=your-authentication-secret
```

3. Run the development server:
```bash
npm run dev
```

4. Open [http://localhost:3000](http://localhost:3000) in your browser.

## Environment Variables

- `NEXT_PUBLIC_API_BASE_URL`: The base URL for the backend API (default: http://localhost:8000)
- `NEXTAUTH_SECRET`: Secret key for authentication (should match backend secret)

## Available Scripts

- `npm run dev`: Starts the development server
- `npm run build`: Creates an optimized production build
- `npm run start`: Starts the production server
- `npm run lint`: Lints the codebase
- `npm run test`: Runs unit tests
- `npm run test:e2e`: Runs end-to-end tests

## Project Structure

```
frontend/
├── app/                    # Next.js App Router pages and layouts
│   ├── (auth)/            # Authentication-related pages
│   ├── dashboard/         # User dashboard
│   ├── api/               # Client-side API routes
│   └── globals.css        # Global styles
├── components/            # Reusable UI components
│   ├── ui/                # Base UI components
│   ├── auth/              # Authentication components
│   └── todo/              # Todo-specific components
├── lib/                   # Utility functions and helpers
├── hooks/                 # Custom React hooks
├── types/                 # TypeScript type definitions
├── services/              # API service clients
├── public/                # Static assets
└── package.json
```

## API Integration

This frontend connects to a FastAPI backend for all data operations. The API endpoints include:

- Authentication: `/auth/token`, `/auth/me`
- Todos: `/todos/` (GET, POST, PUT, DELETE)
- Users: `/users/me` (GET, PUT)

## Authentication Flow

The application uses JWT-based authentication with Better Auth:
1. User logs in via the authentication API
2. JWT token is stored securely in httpOnly cookies
3. Tokens are automatically attached to authenticated requests
4. Token refresh occurs automatically when expired

## Accessibility Features

- Proper focus management with keyboard navigation
- Semantic HTML structure with appropriate heading hierarchy
- ARIA attributes where appropriate for screen readers
- Sufficient color contrast (WCAG AA compliant)
- Form labels and error messaging for accessibility

## Responsive Design

The application follows a mobile-first approach using Tailwind CSS, ensuring optimal viewing experience across devices:
- Mobile (320px - 768px): Touch-friendly interface with appropriate spacing
- Tablet (768px - 1024px): Optimized for tablet usage
- Desktop (1024px+): Full desktop experience with advanced features