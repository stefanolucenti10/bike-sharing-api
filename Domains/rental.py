from dataclasses import dataclass
from datetime import datetime
import uuid
from typing import Optional

@dataclass
class Rental:
    rental_id: str
    user: object
    bike: object
    status: str = "active"
    start_date: datetime = datetime.now()
    end_date: Optional[datetime] = None

    @staticmethod
    def create(user, bike) -> 'Rental':
        return Rental(rental_id=str(uuid.uuid4()), user=user, bike=bike, status="active", start_date=datetime.now())

    def close(self):
        self.status = "closed"
        self.end_date = datetime.now()
