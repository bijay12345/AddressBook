from typing import List

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.schemas.address import AddressUpdate, AddressCreate, AddressRead
from app.services import address_service

router = APIRouter(prefix="/address", tags=["Addresses"])


@router.post("", response_model=AddressRead)
def create_address(data: AddressCreate, db:Session = Depends(get_db)):
    return address_service.create_address(db, data)

@router.get("", response_model=List[AddressRead])
def list_addresses(db:Session = Depends(get_db)):
    return address_service.list_address(db)
