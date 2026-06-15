from fastapi import APIRouter, HTTPException, status
from core.database import get_db
from core.security import hash_password, verify_password, create_access_token
from models.schemas import UserRegister, UserLogin
from bson import ObjectId

router = APIRouter()

@router.post("/register", status_code=201)
async def register(user: UserRegister):
    db = get_db()
    existing = await db.users.find_one({"email": user.email})
    if existing:
        raise HTTPException(status_code=400, detail="Email already registered")

    new_user = {
        "name": user.name,
        "email": user.email,
        "password": hash_password(user.password),
    }
    result = await db.users.insert_one(new_user)
    token = create_access_token({"sub": str(result.inserted_id), "email": user.email, "name": user.name})
    return {"access_token": token, "token_type": "bearer", "name": user.name}

@router.post("/login")
async def login(user: UserLogin):
    db = get_db()
    found = await db.users.find_one({"email": user.email})
    if not found or not verify_password(user.password, found["password"]):
        raise HTTPException(status_code=401, detail="Invalid credentials")

    token = create_access_token({"sub": str(found["_id"]), "email": found["email"], "name": found["name"]})
    return {"access_token": token, "token_type": "bearer", "name": found["name"]}
