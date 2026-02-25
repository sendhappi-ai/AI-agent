import { FormEvent, useState } from 'react'
import api, { setAuthToken } from '../services/api'
import { useAuth } from '../context/AuthContext'

export const LoginPage = () => {
  const { setToken } = useAuth()
  const [email, setEmail] = useState('')
  const [password, setPassword] = useState('')

  const onSubmit = async (e: FormEvent) => {
    e.preventDefault()
    const res = await api.post('/auth/login', { email, password })
    const token = res.data.access_token
    setToken(token)
    setAuthToken(token)
  }

  return (
    <form onSubmit={onSubmit}>
      <h2>Login</h2>
      <input value={email} onChange={(e) => setEmail(e.target.value)} placeholder="Email" />
      <input value={password} onChange={(e) => setPassword(e.target.value)} placeholder="Password" type="password" />
      <button type="submit">Sign In</button>
    </form>
  )
}
