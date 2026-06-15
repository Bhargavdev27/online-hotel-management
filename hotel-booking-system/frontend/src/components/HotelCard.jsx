import { Link } from 'react-router-dom'

export default function HotelCard({ hotel }) {
  return (
    <div className="bg-white rounded-2xl shadow-md hover:shadow-xl transition-shadow overflow-hidden">
      <div className="relative">
        <img
          src={hotel.image_url || 'https://images.unsplash.com/photo-1566073771259-6a8506099945?w=600'}
          alt={hotel.name}
          className="w-full h-52 object-cover"
          onError={(e) => { e.target.src = 'https://images.unsplash.com/photo-1566073771259-6a8506099945?w=600' }}
        />
        <span className="absolute top-3 right-3 bg-green-500 text-white text-xs px-2 py-1 rounded-full font-medium">
          {hotel.available_rooms} rooms left
        </span>
      </div>
      <div className="p-5">
        <h3 className="text-lg font-bold text-gray-800">{hotel.name}</h3>
        <p className="text-sm text-gray-500 flex items-center gap-1 mt-1">
          📍 {hotel.location}
        </p>
        <p className="text-sm text-gray-600 mt-2 line-clamp-2">{hotel.description}</p>
        <div className="flex flex-wrap gap-1 mt-3">
          {hotel.amenities.slice(0, 3).map((a) => (
            <span key={a} className="bg-blue-50 text-blue-700 text-xs px-2 py-1 rounded-full">{a}</span>
          ))}
          {hotel.amenities.length > 3 && (
            <span className="text-xs text-gray-400">+{hotel.amenities.length - 3} more</span>
          )}
        </div>
        <div className="flex items-center justify-between mt-4">
          <div>
            <span className="text-2xl font-bold text-blue-600">₹{hotel.price_per_night.toLocaleString()}</span>
            <span className="text-gray-400 text-sm"> /night</span>
          </div>
          <Link
            to={`/hotels/${hotel.id}`}
            className="bg-blue-600 hover:bg-blue-700 text-white px-4 py-2 rounded-lg text-sm font-medium transition"
          >
            View Details
          </Link>
        </div>
      </div>
    </div>
  )
}
