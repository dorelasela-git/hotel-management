import { Navbar } from '../components/Navbar'
import { PhotoSlot } from '../components/PhotoSlot'
import { RoomCards } from '../components/RoomCards'
import './style/DashboardPage.css'

export function DashboardPage() {
  return (
    <div className="landing-page">
      <Navbar active="dashboard" />

      {/* Hero */}
      <section className="hero">
        <PhotoSlot
          className="hero-photo"
          src="/images/hero.jpg"
          alt="MiaMar Hotel"
          label="Photo needed: hotel exterior or lobby (wide, about 1600 × 900 px)"
        />
        <div className="hero-content">
          <h1 className="hero-title">Welcome to MiaMar Hotel</h1>
          <p className="hero-text">Relax, unwind and enjoy a comfortable stay.</p>
          <a href="#reservations" className="btn-primary hero-cta">
            Find a room
          </a>
        </div>
      </section>

      <main className="landing-main">
        {/* About */}
        <section className="landing-section about">
          <div className="about-text">
            <h2 className="section-title">About us</h2>
            <p>
              Placeholder: a short introduction to MiaMar Hotel, its history and what makes it
              a good place to stay.
            </p>
            <p>Placeholder: a second paragraph about the hotel's service or location.</p>
          </div>
          <PhotoSlot
            className="about-photo"
            src="/images/about.jpg"
            alt="About MiaMar Hotel"
            label="Photo needed: building, terrace or lobby (about 800 × 600 px)"
          />
        </section>

        {/* Rooms */}
        <section className="landing-section">
          <h2 className="section-title">Our rooms</h2>
          <RoomCards />
        </section>
      </main>

      <footer className="landing-footer">
        MiaMar Hotel · Address and contact details to be added
      </footer>
    </div>
  )
}
