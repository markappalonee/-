import { useEffect, useState } from 'react'
import { useParams } from 'react-router-dom'

import { downloadPhoto, fetchPhotoById } from '../services/photoService'

export default function PhotoPage() {
  const { id } = useParams()
  const [photo, setPhoto] = useState(null)
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState('')

  useEffect(() => {
    const load = async () => {
      try {
        setLoading(true)
        setError('')
        setPhoto(await fetchPhotoById(id))
      } catch {
        setError('Не удалось загрузить фото.')
      } finally {
        setLoading(false)
      }
    }
    load()
  }, [id])

  const handleDownload = async () => {
    try {
      const response = await downloadPhoto(id)
      const blobUrl = window.URL.createObjectURL(new Blob([response.data]))
      const link = document.createElement('a')
      link.href = blobUrl
      link.setAttribute('download', `photo-${id}.jpg`)
      document.body.appendChild(link)
      link.click()
      link.remove()
    } catch {
      alert('Скачать можно только после покупки.')
    }
  }

  if (loading) return <p>Загрузка...</p>
  if (error) return <p className="error">{error}</p>
  if (!photo) return null

  return (
    <section>
      <h2>{photo.title}</h2>
      {photo.image_url ? <img className="photo-page-image" src={photo.image_url} alt={photo.title} /> : null}
      <p>{photo.description}</p>
      <p>Цена: {photo.price} $</p>
      <button onClick={handleDownload}>Скачать фото</button>
    </section>
  )
}
