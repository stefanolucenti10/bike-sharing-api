from dataclasses import dataclass

@dataclass #data
class Bike:
    code: str
    in_use: bool = False

    @property
    def status(self) -> str:
        return "in_use" if self.in_use else "available"

    def is_available(self) -> bool:
        return not self.in_use

    def set_in_use(self):
        self.in_use = True

    def set_available(self):
        self.in_use = False

    # backward-compatible aliases
    def mark_in_use(self):
        self.set_in_use()

    def mark_available(self):
        self.set_available()
