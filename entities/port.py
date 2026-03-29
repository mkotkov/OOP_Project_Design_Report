from core.controller import Controller
from core.department import Department
from entities.ship import Ship
from enums.locations import Locations
from utils.label_print import label_print

class Port(Department):
    def __init__(self, manager_orders):
        self.ship = Ship()
        self.ship_dict = {}
        self.manager_orders = manager_orders
        super().__init__(Locations.PORT, PortController)


class PortController(Controller):
    def __init__(self, port):
        self.port = port
    
    def handle_commands(self, command):
        label_print(self.port.depart_name.value)
        id: int = 0
        if len(command.split()) > 1:
            id = int(command.split(" ")[-1])

        if command.startswith("check"):
            self.port.check(id, self.port.manager_orders)

        elif command.startswith("take"):
            self.port.manager_orders.append(self.port.take_order(id))

        else:
            print("Unknown command")