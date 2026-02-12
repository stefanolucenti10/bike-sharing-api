from dataclasses import dataclass, field

@dataclass
class User:
    user_id: str
    email: str
    _has_active_rental: bool = field(default=False, init=False, repr=False) # non permette di inserire altre cose
                            #----------------------------------------------
    @property
    def has_active_rental(self) -> bool:
        return self._has_active_rental

    def set_rental_status(self, status: bool):
        self._has_active_rental = bool(status)

    def start_rental(self):
        self.set_rental_status(True)

    def end_rental(self):
        self.set_rental_status(False)
