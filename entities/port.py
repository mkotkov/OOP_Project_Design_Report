import random
from core.controller import Controller
from core.department import Department
from entities.ship import Ship
from enums.locations import Locations
from utils.label_print import label_print
from enums.config import Config
from utils.list_print import list_print

class Port(Department):
    def __init__(self, manager_orders, station):
        self.transp_dict = {}
        self.manager_orders = manager_orders
        self.station = station
        self.transport_type = {
            "ship": Ship
        }

        self.transport_size = {
            "s": {'speed': 5, 'space': 6},
            "l": {'speed': 10, 'space': 10}
        }

        super().__init__(Locations.PORT, PortController)
    
    def buy_new_ship(self, type, size):
        if type not in self.transport_type:
            print("Unknown transport type")
            return

        if size not in self.transport_size:
            print("Unknown size")
            return

        name = input("Ship name: ").strip()
        new_tr = self.transport_type[type](name)

        # safe id
        new_id = max(self.transp_dict.keys(), default=0) + 1
        new_tr.transport_id = new_id

        size_data = self.transport_size[size]
        new_tr.speed = size_data["speed"]
        new_tr.space_lim = size_data["space"]

        self.transp_dict[new_id] = new_tr
    
    def send_transport(self, order_id, ship_id, station):

        ship = self.transp_dict.get(ship_id)
        if not ship:
            print("Ship not found")
            return False

        for i, order in enumerate(self.manager_orders):
            if order.id == order_id:

                if len(ship.space) >= ship.space_lim:
                    print("No space in ship")
                    return False

                ship.space.append(order)
                self.manager_orders.pop(i)

                print(f"Order {order_id} loaded to ship {ship_id}")
                return True

        print("Order not found")
        return False

    def check(self, id: int, orders: list):
        for order in orders:
            if order.id == id:
                order.lst_check[2] = True
                print("Check!")
            else:
                print(f"Order {id} is not fined!")

    def show_help(self):
        print("""
        Commands:
        - transports         → show ships
        - buy ship <size>    → create new ship
        - send <order id> <transport id>  → send order
        - check <order id>   → confirm stage
        """)

class PortController(Controller):
    def __init__(self, port):
        self.port = port
        self.dock = Dock(port.transp_dict)
        self.station = self.port.station
    
    def handle_commands(self, command):
        label_print(self.port.depart_name.value)
        
        id: int = 0
        if len(command.split()) > 1 and command.split(" ")[-1].isdigit():
            id = int(command.split(" ")[-1])

        elif command.startswith("check"):
            self.port.check(id, self.port.manager_orders)
        
        elif command == "transports":
            self.dock.show_ships()

        elif command == "helpl":
            self.port.show_help()
        
        elif command.startswith("send"):
            parts = command.split()

            if len(parts) < 3:
                print("Invalid command")
                return

            order_id = int(parts[1])
            ship_id = int(parts[2])

            success = self.port.send_transport(order_id, ship_id, self.station)

            if success:
                ship = self.port.transp_dict[ship_id]
                ship.order_send(self.station)

        elif command.startswith("buy"):

            if len(self.port.transp_dict) >= Config.TRANSPORT_LIMIT.value:
                print("Coool, but space is full! Use what you have!")
                return

            parts = command.split()

            if len(parts) < 3:
                print("Invalid command")
                return

            transport_type = parts[1]
            size = parts[2]

            self.port.buy_new_ship(transport_type, size)

        else:
            print("Unknown command")


class Dock:
    def __init__(self, transp_dict):
        self.transp_dict = transp_dict
        
    def show_ships(self):
        if not self.transp_dict:
            print("No transports yet")
            return

        list_print(
            self.transp_dict.values(),
            width=Config.LABELE_SIZE.value
        )