import { Navbar } from '../components/Navbar'
import { RoomCards } from '../components/RoomCards'
import './style/ReservationsPage.css'

export function ReservationsPage() {
  return (
    <div className="reservations-page">
      <Navbar active="reservations" />

      <main className="reservations-main">
        <h1 className="reservations-title">My reservations</h1>
        <p className="reservations-subtitle">Search for a room or check your upcoming stays.</p>

        <section className="reservations-card" aria-labelledby="search-title">
          <h2 id="search-title" className="reservations-card-title">
            Find a room
          </h2>

          <form className="search-form" onSubmit={(e) => e.preventDefault()}>
            <div className="form-field">
              <label htmlFor="search-checkin">Check-in</label>
              <input id="search-checkin" type="date" />
            </div>

            <div className="form-field">
              <label htmlFor="search-checkout">Check-out</label>
              <input id="search-checkout" type="date" />
            </div>

            <div className="form-field">
              <label htmlFor="search-guests">Guests</label>
              <input id="search-guests" type="number" min={1} defaultValue={2} />
            </div>

            <button type="submit" className="btn-primary search-submit">
              Search
            </button>
          </form>
        </section>

        <section className="reservations-rooms" aria-labelledby="rooms-title">
          <h2 id="rooms-title" className="reservations-section-title">
            Our rooms
          </h2>
          <RoomCards />
        </section>

        <section className="reservations-card" aria-labelledby="upcoming-title">
          <h2 id="upcoming-title" className="reservations-card-title">
            Upcoming reservations
          </h2>
          <p className="reservations-empty">You have no upcoming reservations.</p>
        </section>
      </main>
    </div>
  )
}
