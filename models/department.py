from typing import Protocol


class Department(Protocol):
    
    def handle_commands(self, command):
        ...