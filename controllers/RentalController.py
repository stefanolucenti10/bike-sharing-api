class RentalController:
    def __init__(self, rental_service, user_service=None, fleet_service=None):
        self.rental_service = rental_service
        self.user_service = user_service
        self.fleet_service = fleet_service

    def start_rental_flow(self, user_id: str, bike_code: str):
        user = self.user_service.find_user(user_id) if self.user_service else None
        bike = self.fleet_service.find_bike(bike_code) if self.fleet_service else None
        return self.rental_service.create_rental(user, bike)

    def end_rental_flow(self, rental_id: str):
        return self.rental_service.close_rental(rental_id)

    def get_active_rentals_flow(self):
        return self.rental_service.list_active_rentals()

    def get_bike_by_user(self, user_id: str):
        return self.rental_service.get_bike_by_user(user_id)

    def get_user_by_bike(self, bike_code: str):
        return self.rental_service.get_user_by_bike(bike_code)
