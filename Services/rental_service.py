from Repositories.rental_repository import RentalRepository
from Repositories.user_repository import UserRepository
from Repositories.bike_repository import BikeRepository
from Domains.rental import Rental

class RentalService:
    def __init__(self, rental_repo: RentalRepository, user_repo: UserRepository, bike_repo: BikeRepository):
        self.rental_repo = rental_repo
        self.user_repo = user_repo
        self.bike_repo = bike_repo

    def create_rental(self, user, bike) -> Rental:
        if not user:
            raise ValueError("User does not exist")
        if user.has_active_rental:
            raise ValueError("User already has an active rental")

        if not bike:
            raise ValueError("Bike does not exist")
        if not bike.is_available():
            raise ValueError("Bike is already in use")

        rental = Rental.create(user, bike)
        bike.set_in_use()
        user.start_rental()
        self.bike_repo.save(bike)
        self.user_repo.save(user)
        self.rental_repo.save(rental)
        return rental

    def close_rental(self, rental_id: str):
        rental = self.rental_repo.find_by_id(rental_id)
        if not rental or rental.status != 'active':
            raise ValueError("Active rental not found")

        bike = getattr(rental, 'bike', None)
        user = getattr(rental, 'user', None)
        if bike:
            bike.set_available()
            self.bike_repo.save(bike)
        if user:
            user.end_rental()
            self.user_repo.save(user)
        self.rental_repo.close(rental_id)

    def list_active_rentals(self):
        return self.rental_repo.list_active()

    def get_bike_by_user(self, user_id: str):
        actives = self.rental_repo.find_active_by_user(user_id)
        return actives[0] if actives else None

    def get_user_by_bike(self, bike_code: str):
        actives = self.rental_repo.find_active_by_bike(bike_code)
        return actives[0] if actives else None
