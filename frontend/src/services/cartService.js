import api from './api'

export const fetchCart = async () => {
  const { data } = await api.get('/cart')
  return data
}

export const addToCart = async (photoId) => api.post('/cart/add', { photo_id: photoId })

export const removeFromCart = async (photoId) => api.delete(`/cart/remove/${photoId}`)
