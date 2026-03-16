from models.commands import Location


class Manager:
    

    def __init__(self, name):
        self._name = name
        self.orders = []
        self.location = "office"

    @property
    def manager_name(self):
        return self._name
    
    def get_manager_name(self):
        return self._name

    def choose_order(self, order):
        self.orders.append(order)


