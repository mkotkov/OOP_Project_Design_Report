from enums.locations import Locations


class Manager:
    
    def __init__(self, name):
        self.name = name
        self._orders = []
        self._location = Locations.DEFAULT

    @property
    def location(self):
        return self._location
    
    @property
    def get_orders(self):
        return self._orders

    def set_location(self, location: Locations):
        self._location = location

    