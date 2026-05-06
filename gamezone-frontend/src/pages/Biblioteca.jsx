import { useState, useEffect } from 'react'
import { useNavigate } from 'react-router-dom'
import { useAuth } from '../context/AuthContext'
import { getBiblioteca } from '../services/compraService'

export default function Biblioteca() {
  const [biblioteca, setBiblioteca] = useState([])
  const { usuario, logout } = useAuth()
  const navigate = useNavigate()

  useEffect(() => {
    if (!usuario) { navigate('/login'); return }
    cargarBiblioteca()
  }, [])

  const cargarBiblioteca = async () => {
    try {
      const data = await getBiblioteca(usuario.id)
      setBiblioteca(data)
    } catch (err) {
      console.error(err)
    }
  }

  return (
    <div style={styles.container}>
      <nav style={styles.nav}>
        <h1 style={styles.logo}>🎮 GameZone</h1>
        <div style={styles.navLinks}>
          <button style={styles.navBtn} onClick={() => navigate('/tienda')}>Tienda</button>
          <button style={styles.navBtnRed} onClick={() => { logout(); navigate('/login') }}>Salir</button>
        </div>
      </nav>

      <h2 style={styles.titulo}>Mi Biblioteca</h2>

      <div style={styles.grid}>
        {biblioteca.length === 0 ? (
          <p style={styles.vacio}>No tienes juegos aún. ¡Ve a la tienda! 🎮</p>
        ) : (
          biblioteca.map((item) => (
            <div key={item.id} style={styles.card}>
              {item.juego.imagen_url && (
                <img src={item.juego.imagen_url} alt={item.juego.nombre} style={styles.imagen} />
              )}
              <div style={styles.cardBody}>
                <h3 style={styles.juegoNombre}>{item.juego.nombre}</h3>
                <p style={styles.plataforma}>🖥️ {item.juego.plataforma}</p>
                <p style={styles.fecha}>Comprado: {new Date(item.fecha_adquisicion).toLocaleDateString()}</p>
                <a href={item.juego.download_url} target="_blank" rel="noopener noreferrer" style={styles.btnDescargar}>
                  ⬇️ Descargar
                </a>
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
  navLinks: { display: 'flex', gap: '12px' },
  navBtn: { padding: '8px 16px', background: '#0f3460', color: 'white', border: 'none', borderRadius: '6px', cursor: 'pointer' },
  navBtnRed: { padding: '8px 16px', background: '#e94560', color: 'white', border: 'none', borderRadius: '6px', cursor: 'pointer' },
  titulo: { textAlign: 'center', padding: '32px', color: '#e94560' },
  grid: { display: 'grid', gridTemplateColumns: 'repeat(auto-fill, minmax(250px, 1fr))', gap: '24px', padding: '0 32px 32px' },
  card: { background: '#16213e', borderRadius: '12px', overflow: 'hidden', border: '1px solid #0f3460' },
  imagen: { width: '100%', height: '150px', objectFit: 'cover' },
  cardBody: { padding: '16px' },
  juegoNombre: { color: '#e94560', margin: '0 0 8px' },
  plataforma: { color: '#aaa', fontSize: '12px', margin: '0 0 4px' },
  fecha: { color: '#aaa', fontSize: '12px', margin: '0 0 12px' },
  btnDescargar: { display: 'block', padding: '10px', background: '#4caf50', color: 'white', borderRadius: '6px', textAlign: 'center', textDecoration: 'none' },
  vacio: { color: '#aaa', textAlign: 'center', gridColumn: '1/-1' }
}
