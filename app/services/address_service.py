from sqlalchemy.orm import Session
from app.repositories import address_repository
from app.schemas.address import AddressCreate, AddressUpdate


class AddressNotFoundError(Exception):
     pass

def create_address(db:Session, data: AddressCreate):
    return address_repository.create(db, data)

def list_address(db:Session):
    return address_repository.list_addresses(db)

def get_address_by_id(db:Session, address_id: int):
    address = address_repository.get_address_by_id(db, id)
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