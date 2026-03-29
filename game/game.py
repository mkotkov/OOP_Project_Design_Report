from core.controller import Controller
from enums.actions import ACTIONS, Actions
from enums.config import Config
from enums.locations import Locations, DEPARTMENTS
from utils.clear_console import clear_console
from utils.label_print import label_print
from dataclasses import dataclass


@dataclass
class GameState:
    def __init__(self):
        self.orders_count: int = 0
        self.completed_orders: int = 0
        self.failed_orders: int = 0


class Game:
    def __init__(self, manager, post, warehouse,port, stations):
        self.states = GameState()
        self.manager = manager(input("Yor name:").strip())
        self.orders = self.manager.orders
        self.post = post(self.orders)
        self.station = stations(self.post, self.states)     
        self.port = port(self.orders, self.station)

        self.warehouse = warehouse(self.orders)
            
        self.departments = {
            Locations.POST: self.post,
            Locations.WAREHOUSE: self.warehouse,
            Locations.PORT: self.port
        }


        self.controller = GameController(self)
       
        self.__str__()

    def __str__(self) -> str:
        return f"Hello {self.manager.name}"
    
    def start_game(self):
        self.station.start()     
        while True:
            if self.states.failed_orders >= Config.IS_LOSE.value:
                label_print("YOU LOSE")
                print("You should have been better.")
                print(f"Completed:{self.states.completed_orders}\nFailed {self.states.failed_orders}")
                break
            
            if self.states.completed_orders >= Config.IS_WIN.value:
                label_print("YOU WIN")
                print("It's possible that everyone survived, but that's not certain.")
                print(f"Completed:{self.states.completed_orders}\nFailed {self.states.failed_orders}")
                break

            self.controller.navigation()

            

class GameController(Controller):

    def __init__(self, game) -> None:
        self.game = game
        self.current_controller = self.get_current_controller()
        
        self.commands = {
            Actions.ORDERS.value: self.show_orders,
            Actions.STATES.value: self.show_states,
            Actions.HELP.value: self.show_help,
        }

    def get_current_controller(self):
        location = self.game.manager.location
        department = self.game.departments.get(location)
        return department.controller if department else None

    def navigation(self):
        command = input("> ").lower()

        if command in self.commands:
            self.commands[command]()
            return
    
        if command in DEPARTMENTS:
            self.handle_commands(command)
            return

        if self.current_controller:
            self.current_controller.handle_commands(command)
        else:
            print("No controller for this location")

    def handle_commands(self, command: str):
        location = DEPARTMENTS[command]
        self.game.manager.set_location(location)
        
        clear_console()
        label_print(self.game.manager.location.value.upper())

        self.current_controller = self.get_current_controller()

    def show_states(self):
        print("GAME STATES:")
        print(f"Completed:{self.game.states.completed_orders}")
        print(f"Failed {self.game.states.failed_orders}")
    
    def show_orders(self):
        print(f"Orders: {self.game.orders}")
        
    def show_help(self):
        print("""
        Commands:
        - orders    → show orders
        - states    → show states
        - helpl    → show command for location
        GO TO LOCATION
        - office
        - post
        - port
        - warehouse
        """)

