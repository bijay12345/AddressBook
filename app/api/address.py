from typing import List
from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.schemas.address import AddressUpdate, AddressCreate, AddressRead, NearbyAddress
from app.services import address_service
import logging

router = APIRouter(prefix="/address", tags=["Addresses"])

logger = logging.getLogger(__name__)

@router.get("/search", response_model=List[NearbyAddress])
def search_address(latitude: float = Query(ge=-90, le=90), longitude: float = Query(ge=-180, le=180), radius_km: float = Query(gt=0, le=100), db: Session = Depends(get_db)):
    logger.info(f"ADDRESS SEARCH [latitude={latitude} longitude={longitude} radius={radius_km}]")
    return address_service.search_nearby(db, latitude, longitude, radius_km)

@router.post("", response_model=AddressRead)
def create_address(data: AddressCreate, db:Session = Depends(get_db)):
    return address_service.create_address(db, data)

@router.get("/{address_id}", response_model=AddressRead)
def get_address_detail(address_id: int, db: Session = Depends(get_db)):
    return address_service.get_address_by_id(db, address_id)

@router.get("", response_model=List[AddressRead])
def list_addresses(limit:int = Query(default=20, ge=1, le=100), offset:int = Query(default=0, ge=0), db:Session = Depends(get_db)):
    return address_service.list_address(db, limit, offset)


@router.put("/{address_id}", response_model=AddressRead)
def update_address(address_id: int, data: AddressUpdate, db:Session = Depends(get_db)):
    return address_service.update_address(db, address_id, data)

@router.delete("/{address_id}", status_code=204)
def delete_address(address_id: int, db:Session = Depends(get_db)):
    address_service.delete_address(db, address_id)




    
