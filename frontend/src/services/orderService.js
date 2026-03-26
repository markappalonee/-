import api from './api'

export const createOrder = async () => {
  const { data } = await api.post('/orders/create')
  return data
}

export const payOrder = async (orderId) => {
  const { data } = await api.post(`/orders/${orderId}/pay`)
  return data
}

export const fetchPurchases = async () => {
  const { data } = await api.get('/purchases')
  return data.results || data
}
