from Repositories.bike_repository import BikeRepository
from Domains.bike import Bike

class FleetService:
    def __init__(self, bike_repo: BikeRepository):
        self.bike_repo = bike_repo

    def register_new_bike(self, code: str) -> Bike:
        bike = Bike(code=code)
        self.bike_repo.add(bike)
        return bike

    def find_bike(self, code: str) -> Bike:
        return self.bike_repo.find_by_code(code)

    def list_fleet(self):
        return self.bike_repo.list_all()

    def remove_bike(self, code: str):
        bike = self.bike_repo.find_by_code(code)
        if bike and not bike.in_use:
            self.bike_repo.remove(code)
        else:
            raise ValueError("Bike not found or in use")
