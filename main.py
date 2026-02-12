from fastapi import FastAPI
import uvicorn

# Import repositories
from Repositories.bike_repository import BikeRepository
from Repositories.user_repository import UserRepository
from Repositories.rental_repository import RentalRepository

# Import services
from Services.user_service import UserService
from Services.fleet_service import FleetService
from Services.rental_service import RentalService

# Import controllers
from controllers.UserController import UserController
from controllers.FleetController import FleetController
from controllers.RentalController import RentalController

# Import routes
from Routes import user_routes, rental_routes, fleet_routes

# Initialize FastAPI app
app = FastAPI(
    title="Bike Sharing API",
    description="REST API for local bike-sharing service",
    version="1.0.0"
)

# Initialize repositories (in-memory)
bike_repo = BikeRepository()
user_repo = UserRepository()
rental_repo = RentalRepository()

# Initialize services
user_service = UserService(user_repo)
fleet_service = FleetService(bike_repo)
rental_service = RentalService(rental_repo, user_repo, bike_repo)

# Initialize controllers
user_ctrl = UserController(user_service)
fleet_ctrl = FleetController(fleet_service)
rental_ctrl = RentalController(rental_service, user_service, fleet_service)

# Inject controllers into routes
user_routes.user_controller = user_ctrl
fleet_routes.fleet_controller = fleet_ctrl
rental_routes.rental_controller = rental_ctrl
rental_routes.user_service = user_service
rental_routes.fleet_service = fleet_service

# Include routers
app.include_router(user_routes.router)
app.include_router(fleet_routes.router)
app.include_router(rental_routes.router)


@app.get("/", tags=["root"])
def read_root():
    """Welcome endpoint - API documentation available at /docs"""
    return {
        "message": "Welcome to Bike Sharing API",
        "documentation": "/docs",
        "endpoints": {
            "users": "/users",
            "bikes": "/bikes", 
            "rentals": "/rentals"
        }
    }


@app.get("/health", tags=["health"])
def health_check():
    """Health check endpoint"""
    return {"status": "ok", "service": "bike-sharing-api"}


def demo():
    """Demo function for testing logic without API"""
    print('=== DEMO MODE ===')
    print('Registering user u1')
    user = user_ctrl.register_user_flow('u1@example.com')
    print('Adding bike b100')
    fleet_ctrl.add_bike_flow('b100')

    print('Starting rental for', user.user_id, '-> b100')
    rental = rental_ctrl.start_rental_flow(user.user_id, 'b100')
    print('Rental created:', rental)

    print('Active rentals:')
    for r in rental_ctrl.get_active_rentals_flow():
        print(r)

    print('Closing rental')
    rental_ctrl.end_rental_flow(rental.rental_id)
    print('Active rentals after close:', rental_ctrl.get_active_rentals_flow())


if __name__ == '__main__':
    import sys
    
    if len(sys.argv) > 1 and sys.argv[1] == 'demo':
        demo()
    else:
        # Run REST API with uvicorn
        uvicorn.run(
            "main:app",
            host="0.0.0.0",
            port=8000,
            reload=True,
            log_level="info"
        )

