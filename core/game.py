import os
from enums.navigation import Navigation, DEPARTMENTS
from utilities.clear_console import clear_console


class Game:
    orders = 0
    completed_orders = 0
    failed_orders = 0
    reputation = 0

    def __init__(self, manager, post, warehouse, stations):
        self.manager = manager
        self.post = post
        self.warehause = warehouse
        self.station = stations(self.post)
        

    def start_game(self):
        self.station.start()
        print(f"Hello {self.manager.name}")
        
        # self.problem = 0
        # self.reputation = 100

        while True:
            self.navigation()

    def navigation(self):



        command = input("> ").lower()
        point = DEPARTMENTS.get(command) 
        if command in DEPARTMENTS:
            clear_console() 
            self.manager.set_location(point)
            print("+" + ("-" * 40), end="+\n")
            print("|" + self.manager.location.value.upper().center(40, ' ') + '|')
            print("+" + ("-" * 40), end="+\n")
        else:
            self.handle_location_command(command)
    
    def handle_location_command(self, command):
        if self.manager.location == Navigation.POST:
            self.post.handle_commands(command)
        elif self.manager.location == Navigation.PORT:
            pass  
        else:
            print("Unknown command")
    
