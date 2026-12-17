import { useEffect, useState } from 'react'
import { apiClient } from '../api/client'
import { PhotoSlot } from './PhotoSlot'
import './RoomCards.css'

/** One row of GET /api/room-types. DECIMAL columns may arrive as strings. */
interface RoomType {
  id: number
  name: string
  capacity: number
  price_per_night: number | string
  currency: string
}

const roomImages = ['/images/room-1.jpg', '/images/room-2.jpg', '/images/room-3.jpg']

function formatPrice(amount: number | string, currency: string): string {
  return new Intl.NumberFormat('en-GB', { style: 'currency', currency }).format(Number(amount))
}

/** Grid of room type cards, loaded from the API. Shared by the landing and reservations pages. */
export function RoomCards() {
  const [rooms, setRooms] = useState<RoomType[] | null>(null)
  const [failed, setFailed] = useState(false)

  useEffect(() => {
    let cancelled = false
    apiClient
      .get<RoomType[]>('/room-types')
      .then((data) => {
        if (!cancelled) setRooms(data)
      })
      .catch(() => {
        if (!cancelled) setFailed(true)
      })
    return () => {
      cancelled = true
    }
  }, [])

  if (failed) return <p className="room-status">The rooms could not be loaded right now.</p>
  if (!rooms) return <p className="room-status">Loading rooms…</p>
  if (rooms.length === 0) return <p className="room-status">No room types are available yet.</p>

  return (
    <div className="room-grid">
      {rooms.map((room, index) => (
        <a key={room.id} href="#reservations" className="room-card">
          <PhotoSlot
            className="room-photo"
            src={roomImages[index % roomImages.length]}
            alt={room.name}
            label={`Photo needed: ${room.name} (about 800 × 600 px)`}
          />
          <div className="room-card-body">
            <h3>{room.name}</h3>
            <ul className="room-facts">
              <li>
                Up to {room.capacity} {room.capacity === 1 ? 'guest' : 'guests'}
              </li>
              <li>{formatPrice(room.price_per_night, room.currency)} per night</li>
            </ul>
          </div>
        </a>
      ))}
    </div>
  )
}
