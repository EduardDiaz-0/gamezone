import api from '../services/api'
import { useState, useEffect } from 'react'
import { useNavigate } from 'react-router-dom'
import { useAuth } from '../context/AuthContext'
import { getJuegos } from '../services/juegoService'
import { comprarJuego } from '../services/compraService'

export default function Tienda() {
  const [juegos, setJuegos] = useState([])
  const [mensaje, setMensaje] = useState('')
  const { usuario, logout } = useAuth()
  const navigate = useNavigate()

  useEffect(() => {
    cargarJuegos()
  }, [])

  const cargarJuegos = async () => {
    try {
      const data = await getJuegos()
      setJuegos(data)
    } catch (err) {
      console.error(err)
    }
  }

  const handleComprar = async (juegoId) => {
    if (!usuario) {
      navigate('/login')
      return
    }
    try {
      const response = await api.post(`/pagos/crear/${usuario.id}/${juegoId}`)
      // Redirigir al sandbox de MercadoPago
      window.location.href = response.data.sandbox_init_point
    } catch (err) {
      setMensaje('Error al procesar el pago o ya tienes este juego')
      setTimeout(() => setMensaje(''), 3000)
    }
  }
  return (
    <div style={styles.container}>
      <nav style={styles.nav}>
        <h1 style={styles.logo}>🎮 GameZone</h1>
        <div style={styles.navLinks}>
          {usuario ? (
            <>
              <span style={styles.navUser}>Hola, {usuario.email}</span>
              <button style={styles.navBtn} onClick={() => navigate('/biblioteca')}>Mi Biblioteca</button>
              {usuario.es_admin && (
                <button style={styles.navBtn} onClick={() => navigate('/admin')}>Admin</button>
              )}
              <button style={styles.navBtnRed} onClick={() => { logout(); navigate('/login') }}>Salir</button>
            </>
          ) : (
            <>
              <button style={styles.navBtn} onClick={() => navigate('/login')}>Login</button>
              <button style={styles.navBtn} onClick={() => navigate('/registro')}>Registro</button>
            </>
          )}
        </div>
      </nav>

      {mensaje && <div style={styles.mensaje}>{mensaje}</div>}

      <h2 style={styles.titulo}>Catálogo de Juegos</h2>

      <div style={styles.grid}>
        {juegos.length === 0 ? (
          <p style={styles.vacio}>No hay juegos disponibles aún</p>
        ) : (
          juegos.map((juego) => (
            <div key={juego.id} style={styles.card}>
              {juego.imagen_url && (
                <img src={juego.imagen_url} alt={juego.nombre} style={styles.imagen} />
              )}
              <div style={styles.cardBody}>
                <h3 style={styles.juegoNombre}>{juego.nombre}</h3>
                <p style={styles.juegoDesc}>{juego.descripcion}</p>
                <p style={styles.plataforma}>🖥️ {juego.plataforma}</p>
                <div style={styles.cardFooter}>
                  <span style={styles.precio}>${juego.precio.toFixed(2)}</span>
                  <button style={styles.btnComprar} onClick={() => handleComprar(juego.id)}>
                    Comprar
                  </button>
                </div>
              </div>
            </div>
          ))
        )}
      </div>
    </div>
  )
}

const styles = {
  container: { minHeight: '100vh', background: '#1a1a2e', color: 'white' },
  nav: { display: 'flex', justifyContent: 'space-between', alignItems: 'center', padding: '16px 32px', background: '#16213e', borderBottom: '2px solid #e94560' },
  logo: { color: '#e94560', margin: 0 },
  navLinks: { display: 'flex', gap: '12px', alignItems: 'center' },
  navUser: { color: '#aaa', fontSize: '14px' },
  navBtn: { padding: '8px 16px', background: '#0f3460', color: 'white', border: 'none', borderRadius: '6px', cursor: 'pointer' },
  navBtnRed: { padding: '8px 16px', background: '#e94560', color: 'white', border: 'none', borderRadius: '6px', cursor: 'pointer' },
  mensaje: { background: '#4caf50', color: 'white', padding: '12px', textAlign: 'center', fontSize: '16px' },
  titulo: { textAlign: 'center', padding: '32px', color: '#e94560' },
  grid: { display: 'grid', gridTemplateColumns: 'repeat(auto-fill, minmax(250px, 1fr))', gap: '24px', padding: '0 32px 32px' },
  card: { background: '#16213e', borderRadius: '12px', overflow: 'hidden', border: '1px solid #0f3460' },
  imagen: { width: '100%', height: '150px', objectFit: 'cover' },
  cardBody: { padding: '16px' },
  juegoNombre: { color: '#e94560', margin: '0 0 8px' },
  juegoDesc: { color: '#aaa', fontSize: '14px', margin: '0 0 8px' },
  plataforma: { color: '#aaa', fontSize: '12px', margin: '0 0 12px' },
  cardFooter: { display: 'flex', justifyContent: 'space-between', alignItems: 'center' },
  precio: { color: '#4caf50', fontSize: '20px', fontWeight: 'bold' },
  btnComprar: { padding: '8px 16px', background: '#e94560', color: 'white', border: 'none', borderRadius: '6px', cursor: 'pointer' },
  vacio: { color: '#aaa', textAlign: 'center', gridColumn: '1/-1' }
}
