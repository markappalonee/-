import { Link } from 'react-router-dom'

export default function PhotoCard({ photo, onLike, onAddToCart }) {
  return (
    <article className="photo-card">
      <Link to={`/photos/${photo.id}`}>
        {photo.image_url ? <img src={photo.image_url} alt={photo.title} /> : <div className="img-placeholder" />}
      </Link>
      <h4>{photo.title}</h4>
      <p>{photo.price} $</p>
      <div className="photo-actions">
        <button onClick={() => onLike(photo)}>{photo.liked ? '💙' : '🤍'} {photo.likes_count}</button>
        <button onClick={() => onAddToCart(photo.id)}>В корзину</button>
      </div>
    </article>
  )
}
