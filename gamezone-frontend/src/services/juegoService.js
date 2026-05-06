import api from './api'

export const getJuegos = async () => {
  const response = await api.get('/juegos/')
  return response.data
}

export const getJuego = async (id) => {
  const response = await api.get(`/juegos/${id}`)
  return response.data
}

export const getJuegosPorCategoria = async (categoriaId) => {
  const response = await api.get(`/juegos/categoria/${categoriaId}`)
  return response.data
}

export const crearJuego = async (datos) => {
  const response = await api.post('/juegos/', datos)
  return response.data
}

export const actualizarJuego = async (id, datos) => {
  const response = await api.put(`/juegos/${id}`, datos)
  return response.data
}

export const eliminarJuego = async (id) => {
  const response = await api.delete(`/juegos/${id}`)
  return response.data
}
