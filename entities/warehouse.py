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
    
    def show_help(self):
        print("""
        Commands:

        - items               → show available resources in storage
              
        - add <order_id>      → add resources to order
            *(you will be prompted to enter item and amount)*
              
        - check <order_id>    → confirm warehouse stage for order
        """)

    def check(self, id: int, orders: list):
        for order in orders:
            if order.id == id:
                order.lst_check[1] = True
                print("Check!")
            else:
                print(f"Order {id} is not fined!")



class WarehouseController(Controller):
    def __init__(self, warehouse):
        self.warehouse = warehouse
        
    def handle_commands(self, command):
        label_print(self.warehouse.depart_name.value)
        id: int = 0
        if len(command.split()) > 1 and command.split(" ")[-1].isdigit():
            id = int(command.split(" ")[-1])
        
        if command.startswith("check"):

            try:
                order_id = int(command.split()[-1])
            except (ValueError, IndexError):
                print("Invalid command")
                return

            self.warehouse.check(id, self.warehouse.manager_orders)
        elif command == "helpl":
            self.warehouse.show_help()
        elif command.startswith("add"):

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