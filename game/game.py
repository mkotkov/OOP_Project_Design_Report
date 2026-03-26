import os
from core.controller import Controller
from enums.actions import Actions
from enums.locations import Locations, DEPARTMENTS
from utils.clear_console import clear_console
from utils.label_print import label_print
from dataclasses import dataclass

@dataclass
class GameProperties:
    orders_count = 0
    completed_orders = 0
    failed_orders = 0
    reputation = 0

    def __init__(self, manager, post, warehouse, stations):
        self.manager = manager(input("Yor name:"))
        self.orders = self.manager.get_orders
        self.post = post(self.orders)
        self.warehause = warehouse
        self.station = stations(self.post)
        self.controller = GameController(self)
        self.__str__()
        
class Game(GameProperties):    

    def __str__(self) -> str:
        return f"Hello {self.manager.name}"

    def start_game(self):
        self.station.start()     
        while True:
            self.controller.navigation

class GameController(Controller):
    def __init__(self, game) -> None:
        self.game = game

    @property
    def navigation(self):

        command = input("> ").lower()
        location = DEPARTMENTS.get(command) 
        
        if command == Actions.ORDERS.value:
             print(f"Orders: {self.game.orders}")
        elif command in DEPARTMENTS:
                clear_console()
                self.game.manager.set_location(location)
                label_print(self.game.manager.location.value.upper())
        else:
                self.handle_commands(command)
    

    def handle_commands(self, command):
        if self.game.manager.location == Locations.POST:
            self.game.post.controller.handle_commands(command)
        elif self.game.manager.location == Locations.PORT:
            pass  
        else:
            print("Unknown command")
