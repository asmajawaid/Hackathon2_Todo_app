'use client'

import { useState } from 'react'
import { useRouter } from 'next/navigation'
import { useAuth } from '@/hooks/useAuth'
import { LoginForm } from '@/components/LoginForm'

export default function LoginPage() {
  const router = useRouter()
  const { login, loading, error } = useAuth()
  const [loginError, setLoginError] = useState<string | null>(null)

  const handleLogin = async (email: string, password: string) => {
    setLoginError(null)
    try {
      const result = await login(email, password)
      if (result.success) {
        router.push('/dashboard')
        router.refresh()
      } else {
        setLoginError(result.error || 'Login failed')
      }
    } catch (err) {
      setLoginError('An unexpected error occurred')
      console.error('Login error:', err)
    }
  }

  return (
    <div>
      <div className="text-center">
        <h2 className="mt-6 text-3xl font-extrabold text-gray-900">Sign in to your account</h2>
      </div>
      <LoginForm
        onSubmit={handleLogin}
        loading={loading}
        error={error || loginError}
      />
    </div>
  )
}