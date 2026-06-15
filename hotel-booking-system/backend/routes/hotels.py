from fastapi import APIRouter, HTTPException, Depends
from core.database import get_db
from core.security import get_current_user
from models.schemas import Hotel, HotelOut
from bson import ObjectId

router = APIRouter()

def hotel_serializer(h) -> dict:
    return {
        "id": str(h["_id"]),
        "name": h["name"],
        "location": h["location"],
        "description": h["description"],
        "price_per_night": h["price_per_night"],
        "amenities": h.get("amenities", []),
        "image_url": h.get("image_url"),
        "available_rooms": h.get("available_rooms", 10),
    }

@router.get("/")
async def get_hotels(location: str = None, min_price: float = None, max_price: float = None):
    db = get_db()
    query = {}
    if location:
        query["location"] = {"$regex": location, "$options": "i"}
    if min_price is not None:
        query.setdefault("price_per_night", {})["$gte"] = min_price
    if max_price is not None:
        query.setdefault("price_per_night", {})["$lte"] = max_price

    hotels = await db.hotels.find(query).to_list(100)

    # Seed demo data if DB is empty
    if not hotels:
        demo_hotels = [
            {"name": "Grand Palace Hotel", "location": "Mumbai", "description": "Luxury 5-star hotel with sea view, spa, and fine dining.", "price_per_night": 8500, "amenities": ["WiFi", "Pool", "Spa", "Gym", "Restaurant"], "image_url": "https://images.unsplash.com/photo-1566073771259-6a8506099945?w=600", "available_rooms": 15},
            {"name": "The Royal Stay", "location": "Delhi", "description": "Premium hotel in the heart of the capital with world-class amenities.", "price_per_night": 6200, "amenities": ["WiFi", "Pool", "Restaurant", "Bar", "Concierge"], "image_url": "https://images.unsplash.com/photo-1520250497591-112f2f40a3f4?w=600", "available_rooms": 20},
            {"name": "Sunrise Beach Resort", "location": "Goa", "description": "Beachfront resort with stunning ocean views and water sports.", "price_per_night": 4500, "amenities": ["WiFi", "Beach Access", "Water Sports", "Restaurant", "Bar"], "image_url": "https://images.unsplash.com/photo-1582719508461-905c673771fd?w=600", "available_rooms": 30},
            {"name": "Heritage Haveli", "location": "Jaipur", "description": "Experience royal Rajasthani hospitality in a restored 18th-century haveli.", "price_per_night": 3800, "amenities": ["WiFi", "Pool", "Cultural Shows", "Restaurant", "Desert Safari"], "image_url": "https://images.unsplash.com/photo-1571003123894-1f0594d2b5d9?w=600", "available_rooms": 12},
            {"name": "Mountain Serenity Lodge", "location": "Manali", "description": "Cozy mountain lodge with Himalayan views and adventure activities.", "price_per_night": 2900, "amenities": ["WiFi", "Fireplace", "Trekking", "Restaurant", "Parking"], "image_url": "https://images.unsplash.com/photo-1551882547-ff40c4fe1fa7?w=600", "available_rooms": 18},
            {"name": "City Comfort Inn", "location": "Bangalore", "description": "Modern business hotel with great connectivity and tech-friendly rooms.", "price_per_night": 3200, "amenities": ["WiFi", "Business Center", "Gym", "Restaurant", "Airport Shuttle"], "image_url": "https://images.unsplash.com/photo-1564501049412-61c2a3083791?w=600", "available_rooms": 25},
        ]
        await db.hotels.insert_many(demo_hotels)
        hotels = await db.hotels.find({}).to_list(100)

    return [hotel_serializer(h) for h in hotels]

@router.get("/{hotel_id}")
async def get_hotel(hotel_id: str):
    db = get_db()
    h = await db.hotels.find_one({"_id": ObjectId(hotel_id)})
    if not h:
        raise HTTPException(status_code=404, detail="Hotel not found")
    return hotel_serializer(h)
