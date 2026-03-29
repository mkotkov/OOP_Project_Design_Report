from enum import Enum

class  Actions(Enum):
    ORDERS = "orders"
    STATES = "states"
    
ACTIONS = {
    "orders": Actions.ORDERS,
    "states": Actions.STATES
}