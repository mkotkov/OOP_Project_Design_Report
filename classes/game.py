from datetime import datetime

class Game:
    manager_name = ""
    date = 0
    problem = 0
    reputation = 100
    
    def __init__(self):
        self.date = datetime.now()

    def start_game(self, name):
        self.manager_name = name
        print(f"Hello {self.manager_name}")
        self.problem = 0
        self.reputation = 100
    
    def __delete__(self):
        del self


