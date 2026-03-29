from core.transport import Transport


class Ship(Transport):
    
    def handle_commands(self, command:str):
        ...