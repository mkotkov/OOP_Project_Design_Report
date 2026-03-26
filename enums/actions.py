from enum import Enum

class  Actions(Enum):
    TAKE = "take"
    ORDERS = "orders"
    
ACTIONS = {
    "take": Actions.TAKE,
    "orders": Actions.ORDERS,
}