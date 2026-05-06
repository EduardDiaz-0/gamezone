import api from './api'

export const registrar = async (datos) => {
  const response = await api.post('/usuarios/registro', datos)
  return response.data
}

export const login = async (datos) => {
  const response = await api.post('/usuarios/login', datos)
  return response.data
}

export const getUsuarios = async () => {
  const response = await api.get('/usuarios/')
  return response.data
}
