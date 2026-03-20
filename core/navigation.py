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

COMANDS_mailbox = {
    "goto": Navigation.DEFAULT,
    "read": Navigation.POST,
    "done": Navigation.WAREHOUSE,
    "take": Navigation.PORT,
    "send": Navigation.PORT
}