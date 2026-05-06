import { useState, useEffect } from 'react'
import { useNavigate } from 'react-router-dom'
import { useAuth } from '../context/AuthContext'
import { getJuegos, crearJuego, eliminarJuego } from '../services/juegoService'
import { getCategorias, crearCategoria } from '../services/categoriaService'

export default function Admin() {
  const [juegos, setJuegos] = useState([])
  const [categorias, setCategorias] = useState([])
  const [form, setForm] = useState({ nombre: '', descripcion: '', precio: '', imagen_url: '', download_url: '', plataforma: '', categoria_id: '' })
  const [formCat, setFormCat] = useState({ nombre: '', descripcion: '' })
  const [mensaje, setMensaje] = useState('')
  const { usuario, logout } = useAuth()
  const navigate = useNavigate()

  useEffect(() => {
    if (!usuario || !usuario.es_admin) { navigate('/tienda'); return }
    cargarDatos()
  }, [])

  const cargarDatos = async () => {
    const [j, c] = await Promise.all([getJuegos(), getCategorias()])
    setJuegos(j)
    setCategorias(c)
  }

  const handleCrearJuego = async (e) => {
    e.preventDefault()
    try {
      await crearJuego({ ...form, precio: parseFloat(form.precio), categoria_id: parseInt(form.categoria_id) })
      setMensaje('✅ Juego creado!')
      setForm({ nombre: '', descripcion: '', precio: '', imagen_url: '', download_url: '', plataforma: '', categoria_id: '' })
      cargarDatos()
    } catch (err) {
      setMensaje('❌ Error al crear juego')
    }
    setTimeout(() => setMensaje(''), 3000)
  }

  const handleCrearCategoria = async (e) => {
    e.preventDefault()
    try {
      await crearCategoria(formCat)
      setMensaje('✅ Categoría creada!')
      setFormCat({ nombre: '', descripcion: '' })
      cargarDatos()
    } catch (err) {
      setMensaje('❌ Error al crear categoría')
    }
    setTimeout(() => setMensaje(''), 3000)
  }

  const handleEliminar = async (id) => {
    await eliminarJuego(id)
    cargarDatos()
  }

  return (
    <div style={styles.container}>
      <nav style={styles.nav}>
        <h1 style={styles.logo}>🎮 GameZone Admin</h1>
        <div style={styles.navLinks}>
          <button style={styles.navBtn} onClick={() => navigate('/tienda')}>Tienda</button>
          <button style={styles.navBtnRed} onClick={() => { logout(); navigate('/login') }}>Salir</button>
        </div>
      </nav>

      {mensaje && <div style={styles.mensaje}>{mensaje}</div>}

      <div style={styles.content}>
        {/* Crear Categoría */}
        <div style={styles.section}>
          <h2 style={styles.sectionTitle}>Nueva Categoría</h2>
          <form onSubmit={handleCrearCategoria}>
            <input style={styles.input} placeholder="Nombre" value={formCat.nombre} onChange={(e) => setFormCat({ ...formCat, nombre: e.target.value })} required />
            <input style={styles.input} placeholder="Descripción" value={formCat.descripcion} onChange={(e) => setFormCat({ ...formCat, descripcion: e.target.value })} />
            <button style={styles.button} type="submit">Crear Categoría</button>
          </form>
        </div>

        {/* Crear Juego */}
        <div style={styles.section}>
          <h2 style={styles.sectionTitle}>Nuevo Juego</h2>
          <form onSubmit={handleCrearJuego}>
            <input style={styles.input} placeholder="Nombre" value={form.nombre} onChange={(e) => setForm({ ...form, nombre: e.target.value })} required />
            <input style={styles.input} placeholder="Descripción" value={form.descripcion} onChange={(e) => setForm({ ...form, descripcion: e.target.value })} />
            <input style={styles.input} placeholder="Precio (ej: 0.99)" type="number" step="0.01" value={form.precio} onChange={(e) => setForm({ ...form, precio: e.target.value })} required />
            <input style={styles.input} placeholder="URL de imagen" value={form.imagen_url} onChange={(e) => setForm({ ...form, imagen_url: e.target.value })} />
            <input style={styles.input} placeholder="URL de descarga" value={form.download_url} onChange={(e) => setForm({ ...form, download_url: e.target.value })} required />
            <input style={styles.input} placeholder="Plataforma (ej: Windows)" value={form.plataforma} onChange={(e) => setForm({ ...form, plataforma: e.target.value })} required />
            <select style={styles.input} value={form.categoria_id} onChange={(e) => setForm({ ...form, categoria_id: e.target.value })} required>
              <option value="">Selecciona categoría</option>
              {categorias.map((c) => <option key={c.id} value={c.id}>{c.nombre}</option>)}
            </select>
            <button style={styles.button} type="submit">Crear Juego</button>
          </form>
        </div>

        {/* Lista de juegos */}
        <div style={styles.section}>
          <h2 style={styles.sectionTitle}>Juegos ({juegos.length})</h2>
          {juegos.map((j) => (
            <div key={j.id} style={styles.juegoItem}>
              <span>{j.nombre} — ${j.precio}</span>
              <button style={styles.btnEliminar} onClick={() => handleEliminar(j.id)}>Eliminar</button>
            </div>
          ))}
        </div>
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
  mensaje: { background: '#4caf50', color: 'white', padding: '12px', textAlign: 'center' },
  content: { padding: '32px', display: 'grid', gridTemplateColumns: 'repeat(auto-fit, minmax(300px, 1fr))', gap: '32px' },
  section: { background: '#16213e', padding: '24px', borderRadius: '12px', border: '1px solid #0f3460' },
  sectionTitle: { color: '#e94560', marginTop: 0 },
  input: { width: '100%', padding: '10px', marginBottom: '12px', borderRadius: '6px', border: '1px solid #333', background: '#0f3460', color: 'white', boxSizing: 'border-box' },
  button: { width: '100%', padding: '12px', background: '#e94560', color: 'white', border: 'none', borderRadius: '6px', cursor: 'pointer' },
  juegoItem: { display: 'flex', justifyContent: 'space-between', alignItems: 'center', padding: '10px', background: '#0f3460', borderRadius: '6px', marginBottom: '8px' },
  btnEliminar: { padding: '6px 12px', background: '#e94560', color: 'white', border: 'none', borderRadius: '4px', cursor: 'pointer' }
}
