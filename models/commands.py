from enum import Enum

class Location(Enum):
    POST = "post"
    WAREHOUSE = "warehouse"
    PORT = "port"
    DEFAULT = "office"
    
LOCATIONS = {
    "office": Location.DEFAULT,
    "post": Location.POST,
    "warehouse": Location.WAREHOUSE,
    "port": Location.PORT
}

COMANDS = {
    "goto": Location.DEFAULT,
    "read": Location.POST,
    "done": Location.WAREHOUSE,
    "take": Location.PORT,
    "send": Location.PORT
}