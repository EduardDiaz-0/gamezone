import api from './api'

export const comprarJuego = async (usuarioId, juegoId) => {
  const response = await api.post(`/compras/${usuarioId}/${juegoId}`)
  return response.data
}

export const getCompras = async (usuarioId) => {
  const response = await api.get(`/compras/usuario/${usuarioId}`)
  return response.data
}

export const getBiblioteca = async (usuarioId) => {
  const response = await api.get(`/compras/biblioteca/${usuarioId}`)
  return response.data
}
