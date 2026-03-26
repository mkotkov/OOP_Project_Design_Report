from abc import ABC, abstractmethod

class Transport(ABC):

    @abstractmethod
    def handle_commands(self, command):
        ...