from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field


class AddressCreate(BaseModel):
    street: str = Field(min_length=2, max_length=100)
    city: str = Field(min_length=2, max_length=100)
    state: str = Field(min_length=2, max_length=100)
    postal_code: str = Field(min_length=2, max_length=100)
    country: str = Field(min_length=2, max_length=100)
    longitude: float = Field(ge=-90, le=90)
    latitude: float = Field(ge=-180, le=180)

class AddressUpdate(BaseModel):
    street: str | None = Field(default=None, min_length=2, max_length=100)
    city: str | None = Field(default=None, min_length=2, max_length=100)
    state: str | None = Field(default=None, min_length=2, max_length=100)
    postal_code: str | None = Field(default=None, min_length=2, max_length=100)
    country: str | None = Field(default=None, min_length=2, max_length=100)
    longitude: float | None = Field(default=None, ge=-90, le=90)
    latitude: float | None = Field(default=None, ge=-180, le=180)

class AddressRead(BaseModel):
    id: int
    street: str
    city: str
    state: str
    postal_code: str
    country: str
    longitude: float
    latitude: float
    created_at: datetime
    updated_at: datetime
    model_config = ConfigDict(
        from_attributes=True
    )

class NearbyAddress(AddressRead):
    distance_km: float