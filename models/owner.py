from __future__ import annotations

from typing import Optional, List
from uuid import UUID, uuid4
from datetime import datetime
from pydantic import BaseModel, Field

from .pet import PetBase


class OwnerBase(BaseModel):
    first_name: str = Field(
        ...,
        description="Owner's first name.",
        json_schema_extra={"example": "Zhenqi"},
    )
    last_name: str = Field(
        ...,
        description="Owner's last name.",
        json_schema_extra={"example": "LI"},
    )
    email: str = Field(
        ...,
        description="Contact email for the owner.",
        json_schema_extra={"example": "zl3508@columbia.edu"},
    )
    phone: Optional[str] = Field(
        None,
        description="Contact phone number.",
        json_schema_extra={"example": "+1-202-555-0101"},
    )

    pets: List[PetBase] = Field(
        default_factory=list,
        description="List of pets belonging to this owner.",
        json_schema_extra={
            "example": [
                {
                    "name": "Buddy",
                    "species": "Dog",
                    "breed": "Golden Retriever",
                    "birth_date": "2025-09-13",
                }
            ]
        },
    )

    model_config = {
        "json_schema_extra": {
            "examples": [
                {
                    "first_name": "Zhenqi",
                    "last_name": "LI",
                    "email": "zl3508@columbia.edu",
                    "phone": "+1-202-555-0101",
                    "pets": [
                        {
                            "name": "Buddy",
                            "species": "Dog",
                            "breed": "Golden Retriever",
                            "birth_date": "2025-09-13",
                        }
                    ],
                }
            ]
        }
    }


class OwnerCreate(OwnerBase):
    """Creation payload for an Owner."""
    pass


class OwnerUpdate(BaseModel):
    """Partial update; supply only fields to change."""
    first_name: Optional[str] = Field(None, description="Owner's first name.")
    last_name: Optional[str] = Field(None, description="Owner's last name.")
    email: Optional[str] = Field(None, description="Owner's email.")
    phone: Optional[str] = Field(None, description="Owner's phone.")
    pets: Optional[List[PetBase]] = Field(
        None,
        description="Replace the entire list of pets.",
        json_schema_extra={
            "example": [
                {"name": "Max", "species": "Cat"},
                {"name": "Rocky", "species": "Dog"},
            ]
        },
    )

    model_config = {
        "json_schema_extra": {
            "examples": [
                {"first_name": "Bob"},
                {"pets": [{"name": "Max", "species": "Cat"}]},
            ]
        }
    }


class OwnerRead(OwnerBase):
    """Server representation returned to clients."""
    id: UUID = Field(
        default_factory=uuid4,
        description="Server-generated Owner ID.",
        json_schema_extra={"example": "bbbb1111-cccc-2222-dddd-3333eeee4444"},
    )
    created_at: datetime = Field(
        default_factory=datetime.utcnow,
        description="Creation timestamp (UTC).",
        json_schema_extra={"example": "2025-09-14T12:00:00Z"},
    )
    updated_at: datetime = Field(
        default_factory=datetime.utcnow,
        description="Last update timestamp (UTC).",
        json_schema_extra={"example": "2025-09-14T12:30:00Z"},
    )
