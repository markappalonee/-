import { Navigate, Route, Routes } from 'react-router-dom'

import Layout from './components/Layout'
import About from './pages/About'
import CartPage from './pages/CartPage'
import CategoryPage from './pages/CategoryPage'
import FavoritesPage from './pages/FavoritesPage'
import HomePage from './pages/HomePage'
import LoginPage from './pages/LoginPage'
import MyPurchasesPage from './pages/MyPurchasesPage'
import PhotoPage from './pages/PhotoPage'
import RegisterPage from './pages/RegisterPage'
import { useAuth } from './hooks/useAuth'

function ProtectedRoute({ children }) {
  const { isAuthenticated } = useAuth()
  return isAuthenticated ? children : <Navigate to="/login" replace />
}

export default function App() {
  return (
    <Routes>
      <Route path="/login" element={<LoginPage />} />
      <Route path="/register" element={<RegisterPage />} />

      <Route path="/" element={<Layout />}>
        <Route index element={<HomePage />} />
        <Route path="categories/:slug" element={<CategoryPage />} />
        <Route path="photos/:id" element={<PhotoPage />} />
        <Route path="about" element={<About />} />

        <Route
          path="favorites"
          element={
            <ProtectedRoute>
              <FavoritesPage />
            </ProtectedRoute>
          }
        />
        <Route
          path="cart"
          element={
            <ProtectedRoute>
              <CartPage />
            </ProtectedRoute>
          }
        />
        <Route
          path="purchases"
          element={
            <ProtectedRoute>
              <MyPurchasesPage />
            </ProtectedRoute>
          }
        />
      </Route>
    </Routes>
  )
}
