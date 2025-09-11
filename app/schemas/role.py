"""Pydantic models for role-related endpoints."""

from pydantic import BaseModel


class RoleBase(BaseModel):
    """Base attributes shared by all role models."""

    name: str


class RoleCreate(RoleBase):
    """Schema for creating a role."""

    pass


class Role(RoleBase):
    """Schema returned by the API representing a role."""

    id: str

    class Config:
        orm_mode = True

