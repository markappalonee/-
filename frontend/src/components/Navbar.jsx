import { Link } from 'react-router-dom'

import { useAuth } from '../hooks/useAuth'

export default function Navbar() {
  const { isAuthenticated, logout } = useAuth()

  return (
    <header className="navbar">
      <div>Маркетплейс фотографий</div>
      <div className="navbar-actions">
        {isAuthenticated ? (
          <button onClick={logout}>Выйти</button>
        ) : (
          <>
            <Link to="/login">Войти</Link>
            <Link to="/register">Регистрация</Link>
          </>
        )}
      </div>
    </header>
  )
}
