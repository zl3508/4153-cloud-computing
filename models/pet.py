from __future__ import annotations

from typing import Optional
from uuid import UUID, uuid4
from datetime import date, datetime
from pydantic import BaseModel, Field


class PetBase(BaseModel):
    name: str = Field(
        ...,
        description="Pet's name.",
        json_schema_extra={"example": "Buddy"},
    )
    species: str = Field(
        ...,
        description="Species of the pet (e.g., Dog, Cat).",
        json_schema_extra={"example": "Dog"},
    )
    breed: Optional[str] = Field(
        None,
        description="Breed of the pet, if applicable.",
        json_schema_extra={"example": "Golden Retriever"},
    )
    birth_date: Optional[date] = Field(
        None,
        description="Birth date of the pet (YYYY-MM-DD).",
        json_schema_extra={"example": "2025-09-13"},
    )

    model_config = {
        "json_schema_extra": {
            "examples": [
                {
                    "name": "Buddy",
                    "species": "Dog",
                    "breed": "Golden Retriever",
                    "birth_date": "2025-09-13",
                }
            ]
        }
    }


class PetCreate(PetBase):
    """Creation payload for a Pet."""
    pass


class PetUpdate(BaseModel):
    """Partial update for a Pet; all fields optional."""
    name: Optional[str] = Field(None, description="Pet's name.")
    species: Optional[str] = Field(None, description="Species of the pet.")
    breed: Optional[str] = Field(None, description="Breed of the pet.")
    birth_date: Optional[date] = Field(None, description="Birth date of the pet.")

    model_config = {
        "json_schema_extra": {
            "examples": [
                {"name": "Charlie"},
                {"breed": "Labrador"},
            ]
        }
    }


class PetRead(PetBase):
    """Server representation returned to clients."""
    id: UUID = Field(
        default_factory=uuid4,
        description="Server-generated Pet ID.",
        json_schema_extra={"example": "aaaa1111-bbbb-2222-cccc-3333dddd4444"},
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
