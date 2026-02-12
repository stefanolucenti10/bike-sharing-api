from typing import Dict, List
from Domains.rental import Rental

class RentalRepository:
    def __init__(self):
        self._rentals: Dict[str, Rental] = {}

    def save(self, rental: Rental):
        self._rentals[rental.rental_id] = rental

    def find_by_id(self, rental_id: str) -> Rental:
        return self._rentals.get(rental_id)

    def find_active_by_user(self, user_id: str) -> List[Rental]:
        return [r for r in self._rentals.values() if getattr(r.user, 'user_id', None) == user_id and r.status == 'active']

    def find_active_by_bike(self, bike_code: str) -> List[Rental]:
        return [r for r in self._rentals.values() if getattr(r.bike, 'code', None) == bike_code and r.status == 'active']

    def list_active(self) -> List[Rental]:
        return [r for r in self._rentals.values() if r.status == 'active']

    def close(self, rental_id: str):
        r = self._rentals.get(rental_id)
        if r:
            r.close()
            self._rentals[rental_id] = r
