from fastapi import APIRouter, HTTPException
from app.models import User
from app.firebase import db

router = APIRouter()


@router.post("/create-user")
def create_user(user: User):
    try:
        doc_ref = db.collection("users").document()
        doc_ref.set({
            "name": user.name,
            "email": user.email,
            "password": user.password,  # ⚠️ Don't store plain passwords in production!
        })
        return {"message": "User created successfully"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
