import { useEffect, useState } from 'react'
import { useParams } from 'react-router-dom'

import PhotoGrid from '../components/PhotoGrid'
import { addToCart } from '../services/cartService'
import { likePhotoById, unlikePhotoById } from '../services/likeService'
import { fetchPhotosByCategory } from '../services/photoService'

const SORT_OPTIONS = [
  { value: 'price', label: 'Price ascending' },
  { value: '-price', label: 'Price descending' },
  { value: 'likes', label: 'Most liked' },
  { value: 'new', label: 'Newest' },
]

export default function CategoryPage() {
  const { slug } = useParams()
  const [sort, setSort] = useState('new')
  const [photos, setPhotos] = useState([])
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState('')

  const loadPhotos = async () => {
    try {
      setLoading(true)
      setError('')
      const data = await fetchPhotosByCategory(slug, { sort })
      setPhotos(data.results || data)
    } catch {
      setError('Не удалось загрузить фото категории.')
    } finally {
      setLoading(false)
    }
  }

  useEffect(() => {
    loadPhotos()
  }, [slug, sort])

  const handleLike = async (photo) => {
    try {
      if (photo.liked) await unlikePhotoById(photo.id)
      else await likePhotoById(photo.id)
      await loadPhotos()
    } catch {
      alert('Ошибка лайка. Выполните вход.')
    }
  }

  const handleAddToCart = async (photoId) => {
    try {
      await addToCart(photoId)
      alert('Фото добавлено в корзину')
    } catch {
      alert('Не удалось добавить в корзину')
    }
  }

  return (
    <section>
      <h2>Категория: {slug}</h2>
      <label>
        Сортировка:{' '}
        <select value={sort} onChange={(event) => setSort(event.target.value)}>
          {SORT_OPTIONS.map((option) => (
            <option key={option.value} value={option.value}>
              {option.label}
            </option>
          ))}
        </select>
      </label>

      {loading && <p>Загрузка...</p>}
      {error && <p className="error">{error}</p>}
      {!loading && <PhotoGrid photos={photos} onLike={handleLike} onAddToCart={handleAddToCart} />}
    </section>
  )
}
