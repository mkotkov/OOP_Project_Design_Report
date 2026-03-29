from abc import ABC, abstractmethod

class Department(ABC):
    def __init__(self, depart_name, controller):
        self.depart_name = depart_name
        self.controller = controller(self)
        self.station: object
    
    @abstractmethod
    def check(self, id: int, orders: list):
        ...
    
    @abstractmethod
    def show_help(self):
        ...