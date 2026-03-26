import api from './api'

export const fetchPhotos = async (params = {}) => {
  const { data } = await api.get('/photos', { params })
  return data
}

export const fetchPhotoById = async (id) => {
  const { data } = await api.get(`/photos/${id}`)
  return data
}

export const fetchPhotosByCategory = async (slug, params = {}) => {
  const { data } = await api.get(`/photos/category/${slug}`, { params })
  return data
}

export const downloadPhoto = async (id) =>
  api.get(`/photos/${id}/download`, { responseType: 'blob' })
