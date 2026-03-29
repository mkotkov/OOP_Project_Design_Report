from core.controller import Controller
from core.department import Department
from enums.locations import Locations
from utils.label_print import label_print


class Warehouse(Department):
    def __init__(self, manager_orders):
        
        self.storage = {
            "Wood": 50,
            "Stone": 50,
            "Iron": 50
        }
        
        self.manager_orders = manager_orders

        super().__init__(Locations.WAREHOUSE, WarehouseController)

    def take_item(self, order_id, item, amount):
        for order in self.manager_orders:
            if order.id == order_id:
                if self.storage.get(item, 0) >= amount:
                    self.storage[item] -= amount
                    order.added_items[item] = amount
                    return True
        return False


class WarehouseController(Controller):
    def __init__(self, warehouse):
        self.warehouse = warehouse
        
    def handle_commands(self, command):
        label_print(self.warehouse.depart_name.value)

        if command.startswith("add"):

            if not self.warehouse.manager_orders:
                print("You don't have orders")
                return
            
            try:
                order_id = int(command.split()[-1])
            except ValueError:
                print("Invalid command")
                return

            while True:
                item = input(f"Item for order #{order_id}: ").strip().capitalize()

                if item == "Done":
                    break

                try:
                    amount = int(input(f"Amount {item}: ").strip())
                except ValueError:
                    print("Invalid number")
                    continue

                success = self.warehouse.take_item(order_id, item, amount)

                if not success:
                    print("Not enough resources or wrong order")
        
        elif command == 'items':
            for item in self.warehouse.storage.items():
                print(f"{item[0]}:{item[1]}")
        
        else:
            print("Unknown command")