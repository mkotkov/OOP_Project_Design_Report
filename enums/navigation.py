from enum import Enum

class Navigation(Enum):
    POST = "post"
    WAREHOUSE = "warehouse"
    PORT = "port"
    DEFAULT = "office"
    
DEPARTMENTS = {
    "office": Navigation.DEFAULT,
    "post": Navigation.POST,
    "warehouse": Navigation.WAREHOUSE,
    "port": Navigation.PORT
}


