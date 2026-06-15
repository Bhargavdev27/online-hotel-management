import { useState, useEffect } from 'react'
import { useParams, useNavigate } from 'react-router-dom'
import api from '../api'
import { useAuth } from '../context/AuthContext'

export default function HotelDetail() {
  const { id } = useParams()
  const navigate = useNavigate()
  const { user } = useAuth()

  const [hotel, setHotel] = useState(null)
  const [loading, setLoading] = useState(true)
  const [booking, setBooking] = useState({ check_in: '', check_out: '', guests: 1 })
  const [bookingLoading, setBookingLoading] = useState(false)
  const [success, setSuccess] = useState('')
  const [error, setError] = useState('')

  useEffect(() => {
    api.get(`/hotels/${id}`).then((res) => setHotel(res.data)).finally(() => setLoading(false))
  }, [id])

  const nights = booking.check_in && booking.check_out
    ? Math.max(0, (new Date(booking.check_out) - new Date(booking.check_in)) / (1000 * 60 * 60 * 24))
    : 0

  const handleBook = async () => {
    if (!user) return navigate('/login')
    if (!booking.check_in || !booking.check_out) return setError('Please select check-in and check-out dates.')
    if (nights <= 0) return setError('Check-out must be after check-in.')

    setBookingLoading(true)
    setError('')
    try {
      await api.post('/bookings/', { hotel_id: id, ...booking, guests: Number(booking.guests) })
      setSuccess(`Booking confirmed! Total: ₹${(hotel.price_per_night * nights).toLocaleString()}`)
    } catch (e) {
      setError(e.response?.data?.detail || 'Booking failed. Try again.')
    } finally {
      setBookingLoading(false)
    }
  }

  if (loading) return <div className="text-center py-20 text-gray-500">Loading hotel details...</div>
  if (!hotel) return <div className="text-center py-20 text-red-500">Hotel not found.</div>

  return (
    <div className="max-w-5xl mx-auto px-4 py-12">
      <button onClick={() => navigate(-1)} className="text-blue-600 hover:underline mb-6 flex items-center gap-1">
        ← Back to hotels
      </button>

      <div className="bg-white rounded-2xl shadow-lg overflow-hidden">
        <img
          src={hotel.image_url || 'https://images.unsplash.com/photo-1566073771259-6a8506099945?w=800'}
          alt={hotel.name}
          className="w-full h-72 object-cover"
        />
        <div className="p-8 grid grid-cols-1 lg:grid-cols-3 gap-8">
          {/* Hotel Info */}
          <div className="lg:col-span-2">
            <h1 className="text-3xl font-bold text-gray-800">{hotel.name}</h1>
            <p className="text-gray-500 mt-1 flex items-center gap-1">📍 {hotel.location}</p>
            <p className="text-gray-600 mt-4 leading-relaxed">{hotel.description}</p>

            <h3 className="text-lg font-semibold mt-6 mb-3 text-gray-800">Amenities</h3>
            <div className="flex flex-wrap gap-2">
              {hotel.amenities.map((a) => (
                <span key={a} className="bg-blue-50 text-blue-700 px-3 py-1 rounded-full text-sm">{a}</span>
              ))}
            </div>

            <div className="mt-6 flex items-center gap-2 text-green-600 font-medium">
              <span className="w-3 h-3 bg-green-500 rounded-full inline-block"></span>
              {hotel.available_rooms} rooms available
            </div>
          </div>

          {/* Booking Panel */}
          <div className="bg-gray-50 rounded-2xl p-6 border border-gray-200">
            <div className="text-center mb-4">
              <span className="text-3xl font-bold text-blue-600">₹{hotel.price_per_night.toLocaleString()}</span>
              <span className="text-gray-500 text-sm"> /night</span>
            </div>

            <div className="space-y-4">
              <div>
                <label className="block text-sm font-medium text-gray-700 mb-1">Check-in</label>
                <input
                  type="date"
                  min={new Date().toISOString().split('T')[0]}
                  value={booking.check_in}
                  onChange={(e) => setBooking({ ...booking, check_in: e.target.value })}
                  className="w-full border border-gray-300 rounded-lg px-3 py-2 text-sm focus:ring-2 focus:ring-blue-500 focus:outline-none"
                />
              </div>
              <div>
                <label className="block text-sm font-medium text-gray-700 mb-1">Check-out</label>
                <input
                  type="date"
                  min={booking.check_in || new Date().toISOString().split('T')[0]}
                  value={booking.check_out}
                  onChange={(e) => setBooking({ ...booking, check_out: e.target.value })}
                  className="w-full border border-gray-300 rounded-lg px-3 py-2 text-sm focus:ring-2 focus:ring-blue-500 focus:outline-none"
                />
              </div>
              <div>
                <label className="block text-sm font-medium text-gray-700 mb-1">Guests</label>
                <select
                  value={booking.guests}
                  onChange={(e) => setBooking({ ...booking, guests: e.target.value })}
                  className="w-full border border-gray-300 rounded-lg px-3 py-2 text-sm focus:ring-2 focus:ring-blue-500 focus:outline-none"
                >
                  {[1,2,3,4,5].map(n => <option key={n}>{n}</option>)}
                </select>
              </div>

              {nights > 0 && (
                <div className="bg-blue-50 rounded-lg p-3 text-sm text-blue-700">
                  {nights} night{nights > 1 ? 's' : ''} × ₹{hotel.price_per_night.toLocaleString()} = <strong>₹{(hotel.price_per_night * nights).toLocaleString()}</strong>
                </div>
              )}

              {error && <p className="text-red-500 text-sm">{error}</p>}
              {success && <p className="text-green-600 text-sm font-medium">{success}</p>}

              <button
                onClick={handleBook}
                disabled={bookingLoading}
                className="w-full bg-blue-600 hover:bg-blue-700 disabled:opacity-60 text-white py-3 rounded-xl font-semibold text-sm transition"
              >
                {bookingLoading ? 'Booking...' : user ? 'Book Now' : 'Login to Book'}
              </button>
            </div>
          </div>
        </div>
      </div>
    </div>
  )
}
