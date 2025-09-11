"""API routes for managing users."""

from typing import List

from bson import ObjectId
from fastapi import APIRouter, HTTPException

from app import database
from app.schemas import User, UserCreate


router = APIRouter(prefix="/users", tags=["users"])


@router.post("/", response_model=User)
def create_user(user: UserCreate) -> User:
    """Create a new user in the database."""

    user_dict = user.dict()

    # Validate role reference if provided
    if user_dict.get("role_id"):
        role = database.db.roles.find_one({"_id": ObjectId(user_dict["role_id"])})
        if not role:
            raise HTTPException(status_code=404, detail="Role not found")
        user_dict["role_id"] = ObjectId(user_dict["role_id"])

    result = database.db.users.insert_one(user_dict)
    user_dict["id"] = str(result.inserted_id)

    if user_dict.get("role_id"):
        user_dict["role_id"] = str(user_dict["role_id"])

    return User(**user_dict)


@router.get("/", response_model=List[User])
def list_users() -> List[User]:
    """Return a list of all users."""

    users = []
    for user in database.db.users.find():
        user["id"] = str(user["_id"])
        if user.get("role_id"):
            user["role_id"] = str(user["role_id"])
        users.append(User(**user))
    return users

