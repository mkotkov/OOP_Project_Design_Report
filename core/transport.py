from abc import ABC, abstractmethod

class Transport(ABC):

    def __init__(self, transport_name, space=10, speed=10):
        self.transport_id:int
        self.transport_name:str = transport_name
        self.space = []
        self.space_lim:int  = space
        self.speed:int = speed

    def __str__(self):
        return f"#{self.transport_id} | {self.transport_name} | Space: {self.space_lim} | Speed: {self.speed}"
    