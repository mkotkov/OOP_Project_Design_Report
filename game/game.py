import os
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
        self.manager = manager
        self.orders = self.manager.get_orders
        self.post = post(self.orders)
        self.warehause = warehouse
        self.station = stations(self.post)
        self.controller = GameController(self)
        

class Game(GameProperties):    
    
    def start_game(self):
        label_print("Simulator of nothing")
        self.station.start()
        print(f"Hello {self.manager.name}")
        
        while True:
            self.controller.navigation()


    
class GameController:
    def __init__(self, game) -> None:
        self.game = game

    def navigation(self):
        command = input("> ").lower()
        location = DEPARTMENTS.get(command) 
        if command in DEPARTMENTS:
                clear_console()
                self.game.manager.set_location(location)
                label_print(self.game.manager.location.value.upper())
        elif command == Actions.ORDERS.value:
             print(f"Order: {self.game.orders }")
        else:
                self.handle_location_command(command)
    

    def handle_location_command(self, command):
        if self.game.manager.location == Locations.POST:
            self.game.post.controller.handle_commands(command)
        elif self.game.manager.location == Locations.PORT:
            pass  
        else:
            print("Unknown command")
