import { useEffect, useState } from 'react'

import PhotoGrid from '../components/PhotoGrid'
import { addToCart } from '../services/cartService'
import { likePhotoById, unlikePhotoById } from '../services/likeService'
import { fetchPhotos } from '../services/photoService'

export default function FavoritesPage() {
  const [photos, setPhotos] = useState([])
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState('')

  const load = async () => {
    try {
      setLoading(true)
      setError('')
      const data = await fetchPhotos({ sort: 'likes' })
      const items = data.results || data
      setPhotos(items.filter((photo) => photo.likes_count > 0))
    } catch {
      setError('Не удалось загрузить избранные фото.')
    } finally {
      setLoading(false)
    }
  }

  useEffect(() => {
    load()
  }, [])

  const handleLike = async (photo) => {
    try {
      if (photo.liked) await unlikePhotoById(photo.id)
      else await likePhotoById(photo.id)
      await load()
    } catch {
      alert('Ошибка обновления избранного.')
    }
  }

  return (
    <section>
      <h2>Избранное</h2>
      {loading && <p>Загрузка...</p>}
      {error && <p className="error">{error}</p>}
      {!loading && <PhotoGrid photos={photos} onLike={handleLike} onAddToCart={addToCart} />}
    </section>
  )
}
