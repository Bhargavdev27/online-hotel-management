from pydantic import BaseModel, EmailStr, Field
from typing import Optional
from datetime import date

# --- User Models ---
class UserRegister(BaseModel):
    name: str
    email: EmailStr
    password: str

class UserLogin(BaseModel):
    email: EmailStr
    password: str

class UserOut(BaseModel):
    id: str
    name: str
    email: str

# --- Hotel Models ---
class Hotel(BaseModel):
    name: str
    location: str
    description: str
    price_per_night: float
    amenities: list[str] = []
    image_url: Optional[str] = None
    available_rooms: int = 10

class HotelOut(Hotel):
    id: str

# --- Booking Models ---
class BookingCreate(BaseModel):
    hotel_id: str
    check_in: date
    check_out: date
    guests: int = Field(ge=1, le=10)

class BookingOut(BaseModel):
    id: str
    user_id: str
    hotel_id: str
    hotel_name: str
    check_in: str
    check_out: str
    guests: int
    total_price: float
    status: str
