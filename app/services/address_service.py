from typing import List

from app.core.geo import haversine_distance
from sqlalchemy.orm import Session
from app.repositories import address_repository
from app.schemas.address import AddressCreate, AddressUpdate, NearbyAddress


class AddressNotFoundError(Exception):
     pass

def create_address(db:Session, data: AddressCreate):
    return address_repository.create(db, data)

def list_address(db:Session, limit:int, offset:int):
    return address_repository.list_addresses(db,limit, offset)

def get_address_by_id(db:Session, address_id: int):
    address = address_repository.get_address_by_id(db, address_id)
    if address is None:
        raise AddressNotFoundError(f"Address {address_id} not found.")
    return address

def update_address(db:Session, address_id:int, data: AddressCreate):
    return address_repository.update_address(db, address_id, data)

def delete_address(db:Session, address_id: int):
    deleted = address_repository.delete_address(db, address_id)
    if deleted is None:
            raise AddressNotFoundError(
                f"Address {address_id} not found"
            )
    return True


def search_nearby(db:Session, latitude:float, longitude: float, radius_km: float) -> List[NearbyAddress]:
    candidates = address_repository.list_within_bounding_box(db, latitude, longitude, radius_km)
    result = []
    for candidate in candidates:
        distance = haversine_distance(latitude, longitude, candidate.latitude, candidate.longitude)
        if distance <= radius_km:
            result.append(NearbyAddress(
                id=candidate.id,
                street=candidate.street,
                city=candidate.city,
                state=candidate.state,
                postal_code=candidate.postal_code,
                country=candidate.country,
                latitude=candidate.latitude,
                longitude=candidate.longitude,
                created_at = candidate.created_at,
                updated_at = candidate.updated_at,
                distance_km=round(
                    distance,
                    2
                )
            ))
    return result