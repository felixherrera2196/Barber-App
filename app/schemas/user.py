"""Pydantic models for user-related endpoints."""

from pydantic import BaseModel, EmailStr
from typing import Optional


class UserBase(BaseModel):
    """Base attributes shared by all user models."""

    username: str
    email: EmailStr
    role_id: Optional[str] = None


class UserCreate(UserBase):
    """Schema for creating a user."""

    pass


class User(UserBase):
    """Schema returned by the API representing a user."""

    id: str

    class Config:
        orm_mode = True

