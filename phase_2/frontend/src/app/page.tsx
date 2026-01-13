'use client'

import { useEffect } from 'react'
import { useRouter } from 'next/navigation'

export default function HomePage() {
  const router = useRouter()

  useEffect(() => {
    // Redirect to login page if not authenticated, otherwise to dashboard
    // For now, redirect to login page
    router.push('/(auth)/login')
  }, [router])

  return (
    <div className="flex items-center justify-center min-h-screen bg-gray-50">
      <p className="text-lg text-gray-700">Redirecting...</p>
    </div>
  )
}