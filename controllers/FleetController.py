class FleetController:
    def __init__(self, fleet_service):
        self.fleet_service = fleet_service

    def add_bike_flow(self, code: str):
        return self.fleet_service.register_new_bike(code)

    def get_all_bikes_flow(self):
        return self.fleet_service.list_fleet()

    def find_bike_flow(self, code: str):
        return self.fleet_service.find_bike(code)

    def remove_bike_flow(self, code: str):
        return self.fleet_service.remove_bike(code)
