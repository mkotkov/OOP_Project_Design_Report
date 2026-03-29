from abc import ABC, abstractmethod

class Transport(ABC):

    def __init__(self, transport_name = "", space = 10) -> None:
        self.transport_id:int = 0
        self.transport_name:str = transport_name
        self.space:int = space

    @abstractmethod
    def handle_commands(self, command:str):
        ...