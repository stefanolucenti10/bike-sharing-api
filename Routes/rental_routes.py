from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from datetime import datetime
from typing import List, Optional

router = APIRouter(prefix="/rentals", tags=["rentals"])

# Pydantic models for request/response
class RentalStartRequest(BaseModel):
    user_id: str
    bike_code: str

class RentalResponse(BaseModel):
    rental_id: str
    user_id: Optional[str] = None
    bike_code: Optional[str] = None
    status: str
    start_date: datetime
    end_date: Optional[datetime] = None

    class Config:
        from_attributes = True


# Dependency injection (will be set by main.py)
rental_controller = None
user_service = None
fleet_service = None


@router.post("/start", response_model=RentalResponse, status_code=201)
def start_rental(rental_data: RentalStartRequest):
    """Start a rental - assign bike to user"""
    try:
        rental = rental_controller.start_rental_flow(
            rental_data.user_id,
            rental_data.bike_code
        )
        user = user_service.find_user(rental_data.user_id)
        bike = fleet_service.find_bike(rental_data.bike_code)
        
        return RentalResponse(
            rental_id=rental.rental_id,
            user_id=user.user_id if user else None,
            bike_code=bike.code if bike else None,
            status=rental.status,
            start_date=rental.start_date,
            end_date=rental.end_date
        )
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/end", response_model=dict, status_code=200)
def end_rental(rental_id: str):
    """Close an active rental"""
    try:
        rental_controller.end_rental_flow(rental_id)
        return {"message": "Rental closed successfully", "rental_id": rental_id}
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("", response_model=List[RentalResponse])
def get_active_rentals():
    """List all active rentals"""
    try:
        rentals = rental_controller.get_active_rentals_flow()
        result = []
        for rental in rentals:
            user = user_service.find_user(rental.user.user_id) if rental.user else None
            bike = fleet_service.find_bike(rental.bike.code) if rental.bike else None
            result.append(RentalResponse(
                rental_id=rental.rental_id,
                user_id=user.user_id if user else None,
                bike_code=bike.code if bike else None,
                status=rental.status,
                start_date=rental.start_date,
                end_date=rental.end_date
            ))
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

