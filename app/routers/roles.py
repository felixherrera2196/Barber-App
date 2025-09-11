"""API routes for managing roles."""

from typing import List

from fastapi import APIRouter

from app import database
from app.schemas import Role, RoleCreate


router = APIRouter(prefix="/roles", tags=["roles"])


@router.post("/", response_model=Role)
def create_role(role: RoleCreate) -> Role:
    """Create a new role in the database."""

    role_dict = role.dict()
    result = database.db.roles.insert_one(role_dict)
    role_dict["id"] = str(result.inserted_id)
    return Role(**role_dict)


@router.get("/", response_model=List[Role])
def list_roles() -> List[Role]:
    """Return a list of all roles."""

    roles = []
    for role in database.db.roles.find():
        role["id"] = str(role["_id"])
        roles.append(Role(**role))
    return roles

