import { useEffect, useMemo, useState } from 'react'

import CartItem from '../components/CartItem'
import { fetchCart, removeFromCart } from '../services/cartService'
import { createOrder, payOrder } from '../services/orderService'

export default function CartPage() {
  const [cart, setCart] = useState({ items: [] })
  const [isPaying, setIsPaying] = useState(false)
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState('')

  const loadCart = async () => {
    try {
      setLoading(true)
      setError('')
      setCart(await fetchCart())
    } catch {
      setError('Не удалось загрузить корзину.')
    } finally {
      setLoading(false)
    }
  }

  useEffect(() => {
    loadCart()
  }, [])

  const totalPrice = useMemo(
    () => cart.items.reduce((sum, item) => sum + Number(item.price || 0), 0).toFixed(2),
    [cart.items],
  )

  const handleRemove = async (photoId) => {
    try {
      await removeFromCart(photoId)
      await loadCart()
    } catch {
      alert('Не удалось удалить фото из корзины.')
    }
  }

  const handlePay = async () => {
    setIsPaying(true)
    try {
      const order = await createOrder()
      await payOrder(order.id)
      alert('Оплата прошла успешно')
      await loadCart()
    } catch {
      alert('Ошибка оплаты.')
    } finally {
      setIsPaying(false)
    }
  }

  return (
    <section>
      <h2>Корзина</h2>
      {loading && <p>Загрузка...</p>}
      {error && <p className="error">{error}</p>}
      {cart.items.map((item) => (
        <CartItem key={item.id} item={item} onRemove={handleRemove} />
      ))}
      <h3>Итого: {totalPrice} $</h3>
      <button onClick={handlePay} disabled={!cart.items.length || isPaying || loading}>
        {isPaying ? 'Оплата...' : 'Pay'}
      </button>
    </section>
  )
}
