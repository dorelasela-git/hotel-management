import { Navbar } from '../components/Navbar'
import { getCurrentUser } from '../auth/session'
import './style/ProfilePage.css'

export function ProfilePage() {
  const user = getCurrentUser()
  const initial = user?.email ? user.email.charAt(0).toUpperCase() : '?'

  return (
    <div className="profile-page">
      <Navbar active="profile" />

      <header className="profile-hero">
        <div className="profile-hero-inner">
          <div className="profile-avatar" aria-hidden="true">
            {initial}
          </div>
          <div className="profile-hero-text">
            <p className="profile-eyebrow">Your account</p>
            <h1 className="profile-title">My profile</h1>
            {user && <p className="profile-subtitle">{user.email}</p>}
          </div>
        </div>
      </header>

      <main className="profile-main">
        {user ? (
          <div className="profile-grid">
            <section className="profile-card" aria-labelledby="account-title">
              <h2 id="account-title" className="profile-card-title">
                Account details
              </h2>
              <dl className="profile-details">
                <div className="profile-row">
                  <dt>Email</dt>
                  <dd>{user.email}</dd>
                </div>
                <div className="profile-row">
                  <dt>Role</dt>
                  <dd>
                    <span className="profile-badge">{user.user_role}</span>
                  </dd>
                </div>
                <div className="profile-row">
                  <dt>Account number</dt>
                  <dd className="profile-mono">{user.id}</dd>
                </div>
              </dl>
            </section>

            <section className="profile-card" aria-labelledby="links-title">
              <h2 id="links-title" className="profile-card-title">
                Quick links
              </h2>
              <ul className="profile-links">
                <li>
                  <a href="#reservations" className="profile-link">
                    <span className="profile-link-label">My reservations</span>
                    <span className="profile-link-arrow" aria-hidden="true">
                      &rsaquo;
                    </span>
                  </a>
                </li>
                <li>
                  <a href="#dashboard" className="profile-link">
                    <span className="profile-link-label">Home</span>
                    <span className="profile-link-arrow" aria-hidden="true">
                      &rsaquo;
                    </span>
                  </a>
                </li>
              </ul>
            </section>
          </div>
        ) : (
          <section className="profile-card profile-card--empty">
            <h2 className="profile-card-title">You are not logged in</h2>
            <p className="profile-empty">Log in to see your account details and reservations.</p>
            <a href="#login" className="btn-primary profile-login">
              Log in
            </a>
          </section>
        )}
      </main>
    </div>
  )
}
