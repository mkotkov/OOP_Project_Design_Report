from enum import Enum

class Config(Enum):
    #properties
    GAME_NAME = "Simulator of nothing"
    
    #interface
    LABELE_SIZE = 100

    #limits
    TRANSPORT_LIMIT = 10
    IS_WIN = 2
    IS_LOSE = 2