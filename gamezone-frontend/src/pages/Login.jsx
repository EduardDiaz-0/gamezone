import { useState } from 'react'
import { useNavigate, Link } from 'react-router-dom'
import { useAuth } from '../context/AuthContext'
import { login } from '../services/usuarioService'

export default function Login() {
  const [form, setForm] = useState({ email: '', password: '' })
  const [error, setError] = useState('')
  const { login: authLogin } = useAuth()
  const navigate = useNavigate()

  const handleSubmit = async (e) => {
    e.preventDefault()
    try {
      const data = await login(form)
      // Decodificar token para obtener datos del usuario
      const payload = JSON.parse(atob(data.access_token.split('.')[1]))
      authLogin(data.access_token, {
        id: payload.sub,
        email: payload.email,
        es_admin: payload.es_admin
      })
      navigate('/tienda')
    } catch (err) {
      setError('Credenciales incorrectas')
    }
  }

  return (
    <div style={styles.container}>
      <div style={styles.card}>
        <h1 style={styles.title}>🎮 GameZone</h1>
        <h2 style={styles.subtitle}>Iniciar Sesión</h2>
        {error && <p style={styles.error}>{error}</p>}
        <form onSubmit={handleSubmit}>
          <input
            style={styles.input}
            type="email"
            placeholder="Email"
            value={form.email}
            onChange={(e) => setForm({ ...form, email: e.target.value })}
            required
          />
          <input
            style={styles.input}
            type="password"
            placeholder="Contraseña"
            value={form.password}
            onChange={(e) => setForm({ ...form, password: e.target.value })}
            required
          />
          <button style={styles.button} type="submit">Entrar</button>
        </form>
        <p style={styles.link}>
          ¿No tienes cuenta? <Link to="/registro">Regístrate</Link>
        </p>
      </div>
    </div>
  )
}

const styles = {
  container: { display: 'flex', justifyContent: 'center', alignItems: 'center', height: '100vh', background: '#1a1a2e' },
  card: { background: '#16213e', padding: '40px', borderRadius: '12px', width: '350px', color: 'white' },
  title: { textAlign: 'center', color: '#e94560', marginBottom: '8px' },
  subtitle: { textAlign: 'center', marginBottom: '24px', color: '#aaa' },
  input: { width: '100%', padding: '12px', marginBottom: '16px', borderRadius: '8px', border: '1px solid #333', background: '#0f3460', color: 'white', boxSizing: 'border-box' },
  button: { width: '100%', padding: '12px', background: '#e94560', color: 'white', border: 'none', borderRadius: '8px', cursor: 'pointer', fontSize: '16px' },
  error: { color: '#e94560', textAlign: 'center' },
  link: { textAlign: 'center', marginTop: '16px', color: '#aaa' }
}
