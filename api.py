
import os

from dotenv import load_dotenv
from itsdangerous import URLSafeTimedSerializer, BadSignature, SignatureExpired
from fastapi import Depends, FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from pydantic import BaseModel, EmailStr, Field

from auth import create_default_admin, login_user, register_user
from database import (
    get_all_complaints,
    get_student_complaints,
    initialize_database,
    save_complaint,
    update_status,
)

load_dotenv()

SECRET_KEY = os.getenv("CAMPUS_SECRET_KEY")
if not SECRET_KEY:
    raise RuntimeError("CAMPUS_SECRET_KEY is not configured")

serializer = URLSafeTimedSerializer(SECRET_KEY)

app = FastAPI(title="CampusCare AI API")

frontend_url = os.getenv("FRONTEND_URL", "http://localhost:5173")

app.add_middleware(
    CORSMiddleware,
    allow_origins=list(set([frontend_url, "http://localhost:5173"])),
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

initialize_database()
create_default_admin()

bearer = HTTPBearer()


class LoginRequest(BaseModel):
    email: EmailStr
    password: str


class RegisterRequest(BaseModel):
    name: str
    email: EmailStr
    password: str


class ComplaintRequest(BaseModel):
    title: str = Field(min_length=3, max_length=120)
    description: str = Field(min_length=10, max_length=2000)
    category: str = Field(min_length=2, max_length=80)
    location: str = Field(min_length=2, max_length=160)


class StatusUpdateRequest(BaseModel):
    status: str


def current_user(
    credentials: HTTPAuthorizationCredentials = Depends(bearer),
):
    try:
        user = serializer.loads(
            credentials.credentials,
            max_age=60 * 60 * 24 * 7,
        )
        return user
    except (BadSignature, SignatureExpired):
        raise HTTPException(
            status_code=401,
            detail="Please log in again",
        )


@app.get("/api/health")
def health_check():
    return {
        "status": "ok",
        "message": "CampusCare AI API is running",
    }


@app.post("/api/register")
def register(data: RegisterRequest):
    if not data.name.strip() or len(data.password) < 8:
        raise HTTPException(
            status_code=400,
            detail="Enter a name and a password of at least 8 characters",
        )

    if not register_user(
        data.name.strip(),
        data.email,
        data.password,
    ):
        raise HTTPException(
            status_code=409,
            detail="Email is already registered",
        )

    return {"message": "Registration successful"}


@app.post("/api/login")
def login(data: LoginRequest):
    user = login_user(data.email, data.password)

    if not user:
        raise HTTPException(
            status_code=401,
            detail="Incorrect email or password",
        )

    token = serializer.dumps(user)

    return {
        "token": token,
        "user": user,
    }


@app.post("/api/complaints")
def create_complaint(
    data: ComplaintRequest,
    user=Depends(current_user),
):
    if user["role"] != "student":
        raise HTTPException(
            status_code=403,
            detail="Only student accounts can submit complaints",
        )

    title = data.title.strip()
    description = data.description.strip()
    category = data.category.strip()
    location = data.location.strip()

    if not all([title, description, category, location]):
        raise HTTPException(
            status_code=400,
            detail="All fields are required",
        )

    text = f"{title} {description}".lower()

    high_terms = (
        "fire",
        "smoke",
        "spark",
        "flood",
        "burst",
        "emergency",
        "danger",
        "exposed wire",
    )

    priority = (
        "High"
        if any(term in text for term in high_terms)
        else "Medium"
    )

    predicted_hours = 4.0 if priority == "High" else 24.0

    save_complaint(
        user["id"],
        title,
        description,
        category,
        location,
        priority,
        predicted_hours,
    )

    return {
        "message": "Complaint submitted successfully",
        "priority": priority,
        "predicted_hours": predicted_hours,
    }


@app.get("/api/dashboard")
def dashboard(user=Depends(current_user)):
    if user["role"] == "admin":
        rows = get_all_complaints()

        complaints = [
            {
                "id": r[0],
                "student": r[1],
                "title": r[2],
                "category": r[3],
                "location": r[4],
                "priority": r[5],
                "predicted_hours": r[6],
                "status": r[7],
                "created_at": r[8],
            }
            for r in rows
        ]

    else:
        rows = get_student_complaints(user["id"])

        complaints = [
            {
                "id": r[0],
                "title": r[1],
                "category": r[2],
                "location": r[3],
                "priority": r[4],
                "predicted_hours": r[5],
                "status": r[6],
                "created_at": r[7],
            }
            for r in rows
        ]

    return {
        "user": user,
        "total_complaints": len(complaints),
        "pending_complaints": sum(
            c["status"] == "Pending" for c in complaints
        ),
        "resolved_complaints": sum(
            c["status"] == "Resolved" for c in complaints
        ),
        "complaints": complaints[:10],
    }


@app.put("/api/complaints/{complaint_id}/status")
def change_complaint_status(
    complaint_id: int,
    data: StatusUpdateRequest,
    user=Depends(current_user),
):
    if user["role"] != "admin":
        raise HTTPException(
            status_code=403,
            detail="Only admin accounts can update complaint status",
        )

    if data.status not in ("Pending", "Resolved"):
        raise HTTPException(
            status_code=400,
            detail="Status must be Pending or Resolved",
        )

    update_status(complaint_id, data.status)

    return {
        "message": "Complaint status updated",
        "status": data.status,
    }
