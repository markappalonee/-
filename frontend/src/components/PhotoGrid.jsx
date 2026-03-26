import PhotoCard from './PhotoCard'

export default function PhotoGrid({ photos, onLike, onAddToCart }) {
  if (!photos.length) {
    return <p>Фотографии не найдены.</p>
  }

  return (
    <div className="photo-grid">
      {photos.map((photo) => (
        <PhotoCard key={photo.id} photo={photo} onLike={onLike} onAddToCart={onAddToCart} />
      ))}
    </div>
  )
}
