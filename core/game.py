from models.manager import Manager
from models.commands import Location, LOCATIONS


class Game:

    orders = 0
    completed_orders = 0
    failed_orders = 0
    reputation = 0  

    def start_game(self, name):
        self.manager = Manager(name)

        print(f"Hello {self.manager.manager_name}")
        self.problem = 0
        self.reputation = 100

        while True:
            print(f"\nYou are in: {self.manager.location}")
            command = input("Where we go?: ").lower()
            self.change_location(command)

    def change_location(self, command):
        location = LOCATIONS.get(command)

        if location:
            self.manager.location = location
            print(f"You moved to {location}")
        else:
            print("Unknown location")
