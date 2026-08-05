from typing import List
from sqlalchemy.orm import Session
from app.models.address import Address
from app.schemas.address import AddressCreate, AddressUpdate
from math import cos, radians
from sqlalchemy import and_


def create(db:Session, data: AddressCreate) -> Address:
    address = Address(**data.model_dump())
    db.add(address)
    db.commit()
    db.refresh(address)
    return address

def get_address_by_id(db:Session, address_id: int) -> Address:
    data = db.query(Address).filter(Address.id == address_id).first()
    return data

def list_addresses(db:Session, limit: int = None, offset: int =None) -> List[Address] : 
    return db.query(Address).offset(offset).limit(limit).all()

def update_address(db:Session, address_id: int, data: AddressUpdate) -> Address:
    address = get_address_by_id(db, address_id=address_id)
    if address is None:
        return None
    updates = data.model_dump(exclude_unset=True)
    for key, value in updates.items():
        setattr(address, key, value)

    db.commit()
    db.refresh(address)
    return address

def delete_address(db:Session, address_id: int):
    address = get_address_by_id(db, address_id)
    if address is None:
        return None

    db.delete(address)
    db.commit()

    return True


def list_within_bounding_box(
    db: Session,
    latitude: float,
    longitude: float,
    radius_km: float,
):
    latitude_delta = radius_km / 111

    longitude_delta = (
        radius_km /
        (111 * cos(radians(latitude)))
    )

    min_lat = latitude - latitude_delta
    max_lat = latitude + latitude_delta

    min_lng = longitude - longitude_delta
    max_lng = longitude + longitude_delta

    return (
        db.query(Address)
        .filter(
            and_(
                Address.latitude >= min_lat,
                Address.latitude <= max_lat,
                Address.longitude >= min_lng,
                Address.longitude <= max_lng,
            )
        )
        .all()
    )