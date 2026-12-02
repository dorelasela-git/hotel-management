import { PhotoSlot } from './PhotoSlot'
import './RoomCards.css'

export const roomTypes = [
  { id: 1, image: '/images/room-1.jpg', name: 'Room type name' },
  { id: 2, image: '/images/room-2.jpg', name: 'Room type name' },
  { id: 3, image: '/images/room-3.jpg', name: 'Room type name' },
]

/** Grid of room type cards, shared by the landing and reservations pages. */
export function RoomCards() {
  return (
    <div className="room-grid">
      {roomTypes.map((room) => (
        <a key={room.id} href="#reservations" className="room-card">
          <PhotoSlot
            className="room-photo"
            src={room.image}
            alt={`Room type ${room.id}`}
            label={`Photo needed: room type ${room.id} (about 800 × 600 px)`}
          />
          <div className="room-card-body">
            <h3>{room.name}</h3>
            <p>Placeholder: short description of this room type.</p>
          </div>
        </a>
      ))}
    </div>
  )
}
