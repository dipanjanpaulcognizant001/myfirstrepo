from typing import List, Dict

from fastapi import FastAPI
from pydantic import BaseModel, EmailStr

app = FastAPI(title="User Creation API")

# In-memory mock storage for testing
mock_users: List[Dict[str, str]] = []


class UserCreate(BaseModel):
    username: str
    email: EmailStr
    password: str


class UserResponse(BaseModel):
    username: str
    email: EmailStr


@app.post("/users", response_model=UserResponse, status_code=201)
def create_user(user: UserCreate) -> UserResponse:
    new_user = {
        "username": user.username,
        "email": user.email,
    }
    mock_users.append(new_user)
    return UserResponse(**new_user)
