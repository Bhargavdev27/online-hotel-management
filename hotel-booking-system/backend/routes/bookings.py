from fastapi import APIRouter, HTTPException, Depends
from core.database import get_db
from core.security import get_current_user
from models.schemas import BookingCreate, BookingOut
from bson import ObjectId
from datetime import datetime

router = APIRouter()

def booking_serializer(b) -> dict:
    return {
        "id": str(b["_id"]),
        "user_id": b["user_id"],
        "hotel_id": b["hotel_id"],
        "hotel_name": b.get("hotel_name", ""),
        "check_in": b["check_in"],
        "check_out": b["check_out"],
        "guests": b["guests"],
        "total_price": b["total_price"],
        "status": b["status"],
    }

@router.post("/", status_code=201)
async def create_booking(booking: BookingCreate, current_user: dict = Depends(get_current_user)):
    db = get_db()

    hotel = await db.hotels.find_one({"_id": ObjectId(booking.hotel_id)})
    if not hotel:
        raise HTTPException(status_code=404, detail="Hotel not found")

    if hotel["available_rooms"] < 1:
        raise HTTPException(status_code=400, detail="No rooms available")

    nights = (booking.check_out - booking.check_in).days
    if nights <= 0:
        raise HTTPException(status_code=400, detail="Check-out must be after check-in")

    total_price = hotel["price_per_night"] * nights

    new_booking = {
        "user_id": current_user["sub"],
        "hotel_id": booking.hotel_id,
        "hotel_name": hotel["name"],
        "check_in": str(booking.check_in),
        "check_out": str(booking.check_out),
        "guests": booking.guests,
        "total_price": total_price,
        "status": "confirmed",
        "created_at": datetime.utcnow().isoformat(),
    }

    result = await db.bookings.insert_one(new_booking)
    await db.hotels.update_one({"_id": ObjectId(booking.hotel_id)}, {"$inc": {"available_rooms": -1}})

    new_booking["_id"] = result.inserted_id
    return booking_serializer(new_booking)

@router.get("/my")
async def get_my_bookings(current_user: dict = Depends(get_current_user)):
    db = get_db()
    bookings = await db.bookings.find({"user_id": current_user["sub"]}).to_list(100)
    return [booking_serializer(b) for b in bookings]

@router.delete("/{booking_id}")
async def cancel_booking(booking_id: str, current_user: dict = Depends(get_current_user)):
    db = get_db()
    booking = await db.bookings.find_one({"_id": ObjectId(booking_id), "user_id": current_user["sub"]})
    if not booking:
        raise HTTPException(status_code=404, detail="Booking not found")

    await db.bookings.update_one({"_id": ObjectId(booking_id)}, {"$set": {"status": "cancelled"}})
    await db.hotels.update_one({"_id": ObjectId(booking["hotel_id"])}, {"$inc": {"available_rooms": 1}})
    return {"message": "Booking cancelled successfully"}
