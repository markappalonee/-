import { Link } from 'react-router-dom'

export default function CategoryCard({ category }) {
  return (
    <Link to={`/categories/${category.slug}`} className="category-card">
      <h3>{category.name}</h3>
      <p>{category.description || 'Без описания'}</p>
    </Link>
  )
}
