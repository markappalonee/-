import api from './api'

export const likePhotoById = (photoId) => api.post(`/photos/${photoId}/like`)
export const unlikePhotoById = (photoId) => api.delete(`/photos/${photoId}/like`)
