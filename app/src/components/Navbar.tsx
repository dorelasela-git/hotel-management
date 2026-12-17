import { clearCurrentUser } from '../auth/session'
import './Navbar.css'

export type NavItem = 'dashboard' | 'reservations' | 'profile'

interface NavbarProps {
  /** The page currently shown, so its link is highlighted */
  active: NavItem
}

const links: { id: NavItem; label: string; href: string }[] = [
  { id: 'dashboard', label: 'Home', href: '#dashboard' },
  { id: 'reservations', label: 'My reservations', href: '#reservations' },
  { id: 'profile', label: 'Profile', href: '#profile' },
]

export function Navbar({ active }: NavbarProps) {
  return (
    <nav className="navbar" aria-label="Main navigation">
      <div className="navbar-inner">
        <a href="#dashboard" className="navbar-brand" aria-label="MiaMar Hotel home">
          <img src="/images/miamar-logo.png" alt="MiaMar Hotel" className="navbar-logo" />
        </a>

        <ul className="navbar-links">
          {links.map((link) => {
            const isActive = link.id === active
            return (
              <li key={link.id}>
                <a
                  href={link.href}
                  className={`navbar-link${isActive ? ' navbar-link--active' : ''}`}
                  aria-current={isActive ? 'page' : undefined}
                >
                  {link.label}
                </a>
              </li>
            )
          })}
        </ul>

        <a href="#login" className="navbar-logout" onClick={clearCurrentUser}>
          Log out
        </a>
      </div>
    </nav>
  )
}
