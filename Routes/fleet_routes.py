from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import List

router = APIRouter(prefix="/bikes", tags=["fleet"])

# Pydantic models for request/response
class BikeRequest(BaseModel):
    code: str

class BikeResponse(BaseModel):
    code: str
    status: str  # "available" or "in_use"
    in_use: bool

    class Config:
        from_attributes = True


# Dependency injection (will be set by main.py)
fleet_controller = None


@router.post("", response_model=BikeResponse, status_code=201)
def add_bike(bike_data: BikeRequest):
    """Add a new bike to the fleet"""
    try:
        bike = fleet_controller.add_bike_flow(bike_data.code)
        return BikeResponse(
            code=bike.code,
            status=bike.status,
            in_use=bike.in_use
        )
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("", response_model=List[BikeResponse])
def list_bikes():
    """List all bikes in the fleet"""
    try:
        bikes = fleet_controller.get_all_bikes_flow()
        return [
            BikeResponse(code=bike.code, status=bike.status, in_use=bike.in_use)
            for bike in bikes
        ]
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/{bike_code}", response_model=BikeResponse)
def get_bike(bike_code: str):
    """Get bike details by code"""
    try:
        bike = fleet_controller.find_bike_flow(bike_code)
        if not bike:
            raise HTTPException(status_code=404, detail="Bike not found")
        return BikeResponse(
            code=bike.code,
            status=bike.status,
            in_use=bike.in_use
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.delete("/{bike_code}", response_model=dict, status_code=200)
def remove_bike(bike_code: str):
    """Remove a bike from the fleet (only if not in use)"""
    try:
        fleet_controller.remove_bike_flow(bike_code)
        return {"message": "Bike removed successfully", "bike_code": bike_code}
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

