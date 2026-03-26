from enums.locations import Locations
from abc import ABC, abstractmethod

class Department(ABC):
    def __init__(self, depart_name, controller):
        self.depart_name = depart_name
        self.controller = controller(self)
    # def handle_commands(self, command):
    #     ...