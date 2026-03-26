import { useEffect, useState } from 'react'
import { Link } from 'react-router-dom'

import { fetchPurchases } from '../services/orderService'

export default function MyPurchasesPage() {
  const [purchases, setPurchases] = useState([])
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState('')

  useEffect(() => {
    const load = async () => {
      try {
        setLoading(true)
        setError('')
        setPurchases(await fetchPurchases())
      } catch {
        setError('Не удалось загрузить покупки.')
      } finally {
        setLoading(false)
      }
    }
    load()
  }, [])

  return (
    <section>
      <h2>Мои покупки</h2>
      {loading && <p>Загрузка...</p>}
      {error && <p className="error">{error}</p>}
      <div className="purchase-grid">
        {purchases.map((purchase) => (
          <Link key={purchase.id} to={`/photos/${purchase.photo}`} className="purchase-item">
            <h4>{purchase.photo_title}</h4>
            <p>Куплено: {new Date(purchase.purchased_at).toLocaleDateString()}</p>
            <p>Оригинал доступен на странице фото</p>
          </Link>
        ))}
      </div>
    </section>
  )
}
