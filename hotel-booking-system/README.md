# 🏨 Hotel Booking Management System

A full-stack web application for hotel reservations built with **FastAPI**, **React**, and **MongoDB**.

## 🖥️ Tech Stack

| Layer | Technology |
|-------|-----------|
| Frontend | React 18, Vite, Tailwind CSS, React Router |
| Backend | FastAPI (Python), Uvicorn |
| Database | MongoDB (via Motor async driver) |
| Auth | JWT (JSON Web Tokens) + bcrypt |

## ✨ Features

- 🔐 User registration & JWT-based authentication
- 🏨 Browse hotels with search by name/city
- 📋 View hotel details, amenities & availability
- 📅 Book hotels with check-in/check-out date picker
- 💰 Automatic total price calculation
- 📖 View & cancel personal bookings
- 🌱 Auto-seeded demo hotel data on first run
- 📱 Fully responsive UI

## 📁 Project Structure

```
hotel-booking-system/
├── backend/
│   ├── main.py               # FastAPI app entry point
│   ├── requirements.txt
│   ├── .env.example
│   ├── core/
│   │   ├── database.py       # MongoDB connection
│   │   └── security.py       # JWT & password hashing
│   ├── models/
│   │   └── schemas.py        # Pydantic models
│   └── routes/
│       ├── auth.py           # Register / Login
│       ├── hotels.py         # Hotel listing & detail
│       └── bookings.py       # Create / View / Cancel bookings
└── frontend/
    ├── index.html
    ├── vite.config.js
    ├── tailwind.config.js
    └── src/
        ├── App.jsx
        ├── api.js            # Axios instance
        ├── context/
        │   └── AuthContext.jsx
        ├── components/
        │   ├── Navbar.jsx
        │   └── HotelCard.jsx
        └── pages/
            ├── Home.jsx
            ├── HotelDetail.jsx
            ├── Login.jsx
            ├── Register.jsx
            └── MyBookings.jsx
```

## 🚀 Getting Started

### Prerequisites
- Python 3.10+
- Node.js 18+
- MongoDB running locally or a MongoDB Atlas URI

---

### Backend Setup

```bash
cd backend

# Create virtual environment
python -m venv venv
source venv/bin/activate      # Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Configure environment
cp .env.example .env
# Edit .env with your MongoDB URI and secret key

# Run the server
uvicorn main:app --reload
```

Backend runs at: `http://localhost:8000`  
API Docs: `http://localhost:8000/docs`

---

### Frontend Setup

```bash
cd frontend

# Install dependencies
npm install

# Run the dev server
npm run dev
```

Frontend runs at: `http://localhost:5173`

---

## 🔌 API Endpoints

### Auth
| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/api/auth/register` | Register new user |
| POST | `/api/auth/login` | Login & get JWT token |

### Hotels
| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/hotels/` | List all hotels (with optional filters) |
| GET | `/api/hotels/{id}` | Get hotel details |

### Bookings
| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/api/bookings/` | Create a booking (auth required) |
| GET | `/api/bookings/my` | Get user's bookings (auth required) |
| DELETE | `/api/bookings/{id}` | Cancel a booking (auth required) |

---

## 🌍 Environment Variables

```env
MONGO_URL=mongodb://localhost:27017
DB_NAME=hotel_booking_db
SECRET_KEY=your-super-secret-key
```

## 📸 Screenshots

> After cloning, run both servers and visit `http://localhost:5173` to see the app.

---

## 👨‍💻 Author

**Bhargav Dev**  
GitHub: [@Bhargavdev27](https://github.com/Bhargavdev27)
