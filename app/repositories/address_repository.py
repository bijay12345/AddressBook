from operator import add
from typing import List

from sqlalchemy.orm import Session
from app.models.address import Address
from app.schemas.address import AddressCreate, AddressUpdate



def create(db:Session, data: AddressCreate) -> Address:
    address = Address(**data.model_dump())
    db.add(address)
    db.commit()
    db.refresh(address)
    return address

def get_address_by_id(db:Session, address_id: int) -> Address:
    return db.query(Address).filter(Address.id == address_id).first()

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