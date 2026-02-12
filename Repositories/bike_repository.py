from typing import Dict, List
from Domains.bike import Bike

class BikeRepository:
    def __init__(self):
        self._bikes: Dict[str, Bike] = {}

    def add(self, bike: Bike):
        if bike.code in self._bikes:
            raise ValueError("Bike code already exists")
        self._bikes[bike.code] = bike

    def find_by_code(self, code: str) -> Bike:
        return self._bikes.get(code)

    def list_all(self) -> List[Bike]:
        return list(self._bikes.values())

    # diagram-friendly aliases
    def find_all(self) -> List[Bike]:
        return self.list_all()

    def remove(self, code: str):
        if code in self._bikes:
            del self._bikes[code]

    def delete(self, bike):
        # accept either code or Bike
        code = bike.code if hasattr(bike, 'code') else bike
        self.remove(code)

    def save(self, bike: Bike):
        self._bikes[bike.code] = bike
