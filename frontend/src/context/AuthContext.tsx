import { createContext, useContext, useMemo, useState } from 'react'

type AuthContextType = {
  token: string
  setToken: (token: string) => void
}

const AuthContext = createContext<AuthContextType>({ token: '', setToken: () => {} })

export const AuthProvider = ({ children }: { children: React.ReactNode }) => {
  const [token, setToken] = useState('')
  const value = useMemo(() => ({ token, setToken }), [token])
  return <AuthContext.Provider value={value}>{children}</AuthContext.Provider>
}

export const useAuth = () => useContext(AuthContext)
