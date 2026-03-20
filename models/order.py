from dataclasses import dataclass

@dataclass
class OrderPropertys:
    id: int   
    destination: str
    status: str
    lst_check = []
    order_items = {str: int}
    


class Order(OrderPropertys):
   
    def __init__(self, deadline):
        self.deadline = deadline

    def is_expired(self):
        del self