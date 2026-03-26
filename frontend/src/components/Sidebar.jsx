import { NavLink } from 'react-router-dom'

export default function Sidebar() {
  return (
    <aside className="sidebar">
      <h2>Photo Store</h2>
      <nav>
        <NavLink to="/">Home</NavLink>
        <NavLink to="/">Categories</NavLink>
        <NavLink to="/favorites">Favorites</NavLink>
        <NavLink to="/cart">Cart</NavLink>
        <NavLink to="/purchases">My Purchases</NavLink>
        <NavLink to="/about">About</NavLink>
      </nav>
    </aside>
  )
}
