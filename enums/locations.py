from enum import Enum

class Locations(Enum):
    POST = "post"
    WAREHOUSE = "warehouse"
    PORT = "port"
    DEFAULT = "office"
    
DEPARTMENTS = {
    "office": Locations.DEFAULT,
    "post": Locations.POST,
    "warehouse": Locations.WAREHOUSE,
    "port": Locations.PORT
}


