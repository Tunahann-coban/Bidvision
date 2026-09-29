import { BrowserRouter, Navigate, NavLink, Outlet, Route, Routes } from 'react-router-dom'
import { AuthProvider, useAuth } from './auth'
import DatasetPage from './pages/DatasetPage'
import LoginPage from './pages/LoginPage'
import PlaygroundPage from './pages/PlaygroundPage'

// Giriş yapılmamışsa login'e yönlendiren kapı bekçisi
function RequireAuth() {
  const { user, loading } = useAuth()
  if (loading) return <p className="center">Yükleniyor…</p>
  if (!user) return <Navigate to="/login" replace />
  return <Outlet />
}

// Üst menü + sayfa içeriği
function Layout() {
  const { user, logout } = useAuth()
  return (
    <div className="layout">
      <header className="topbar">
        <strong>BidVision</strong>
        <nav>
          <NavLink to="/dataset">Eğitim verileri</NavLink>
          <NavLink to="/playground">Deneme</NavLink>
        </nav>
        <span className="who">
          {user?.email} · {user?.role}
        </span>
        <button onClick={() => logout()}>Çıkış yap</button>
      </header>
      <main>
        <Outlet />
      </main>
    </div>
  )
}

export default function App() {
  return (
    <AuthProvider>
      <BrowserRouter>
        <Routes>
          <Route path="/login" element={<LoginPage />} />
          <Route element={<RequireAuth />}>
            <Route element={<Layout />}>
              <Route path="/dataset" element={<DatasetPage />} />
              <Route path="/playground" element={<PlaygroundPage />} />
            </Route>
          </Route>
          <Route path="*" element={<Navigate to="/dataset" replace />} />
        </Routes>
      </BrowserRouter>
    </AuthProvider>
  )
}