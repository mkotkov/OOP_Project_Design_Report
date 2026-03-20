import os
from core.navigation import Navigation, DEPARTMENTS

from models.manager import Manager
from classes.post import Post



class Game:
    orders = 0
    completed_orders = 0
    failed_orders = 0
    reputation = 0

    def __init__(self):
        self.manager = Manager(input("Yor name:"))
        self.post = Post()
        # self.port = Port()
        # self. = 
        

    def start_game(self):
        print(f"Hello {self.manager.name}")
        
        # self.problem = 0
        # self.reputation = 100

        while True:
            self.navigation()

    def navigation(self):
        print(f"\nYou are in: {self.manager.location.value}")
        command = input("> ").lower()
        point = DEPARTMENTS.get(command) 
        if command in DEPARTMENTS:
            self.clear_console() 

            print("+" + ("-" * 40), end="+\n")
            print("|" + Navigation.POST.value.upper().center(40, ' ') + '|')
            print("+" + ("-" * 40), end="+\n")
            print("|" +" ".center(40, ' ') + '|')
            print("|" +" ".center(40, ' ') + '|')
            print("+" + ("-" * 40), end="+")

            self.manager.set_location(point)
        else:
            self.handle_location_command(command)
    
    def handle_location_command(self, command):
        if self.manager.location == Navigation.POST:
            self.post.handle_commands(command)
        elif self.manager.location == Navigation.PORT:
            pass  
        else:
            print("Unknown command")
    
    def clear_console(self):
        os.system('cls' if os.name == 'nt' else 'clear')