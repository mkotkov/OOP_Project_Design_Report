from enum import Enum

class  Actions(Enum):
    ORDERS = "orders"
    STATES = "states"
    HELP = "help"
    
ACTIONS = {
    "orders": Actions.ORDERS,
    "states": Actions.STATES,
    "help": Actions.HELP
}