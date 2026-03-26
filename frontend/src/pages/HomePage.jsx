import { useEffect, useState } from 'react'

import CategoryCard from '../components/CategoryCard'
import { fetchCategories } from '../services/categoryService'

export default function HomePage() {
  const [categories, setCategories] = useState([])
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState('')

  useEffect(() => {
    const load = async () => {
      try {
        setLoading(true)
        setCategories(await fetchCategories())
      } catch {
        setError('Не удалось загрузить категории.')
      } finally {
        setLoading(false)
      }
    }
    load()
  }, [])

  return (
    <section>
      <div className="banner">BR1 2025 — Photo Store</div>
      <h2>Категории</h2>
      {loading && <p>Загрузка...</p>}
      {error && <p className="error">{error}</p>}
      <div className="category-grid">
        {categories.map((category) => (
          <CategoryCard key={category.id} category={category} />
        ))}
      </div>
    </section>
  )
}
