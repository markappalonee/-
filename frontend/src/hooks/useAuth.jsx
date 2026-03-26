import { createContext, useContext, useMemo, useState } from 'react'

import { loginUser, registerUser } from '../services/authService'
import { tokenStorage } from '../services/tokenStorage'

const AuthContext = createContext(null)

export function AuthProvider({ children }) {
  const [accessToken, setAccessToken] = useState(tokenStorage.getAccessToken())
  const [refreshToken, setRefreshToken] = useState(tokenStorage.getRefreshToken())

  const login = ({ access, refresh }) => {
    tokenStorage.setTokens({ access, refresh })
    setAccessToken(access)
    setRefreshToken(refresh)
  }

  const logout = () => {
    tokenStorage.clear()
    setAccessToken(null)
    setRefreshToken(null)
  }

  const register = async (payload) => registerUser(payload)

  const loginRequest = async (payload) => {
    const data = await loginUser(payload)
    login(data)
    return data
  }

  const value = useMemo(
    () => ({
      accessToken,
      refreshToken,
      isAuthenticated: Boolean(accessToken),
      login,
      logout,
      register,
      loginRequest,
    }),
    [accessToken, refreshToken],
  )

  return <AuthContext.Provider value={value}>{children}</AuthContext.Provider>
}

export function useAuth() {
  const context = useContext(AuthContext)
  if (!context) {
    throw new Error('useAuth должен использоваться внутри AuthProvider')
  }
  return context
}
