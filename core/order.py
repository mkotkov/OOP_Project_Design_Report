from dataclasses import dataclass, field
import random

from enums.item_types import ItemType

@dataclass
class OrderProperties:
    id: int = 0   
    destination: str = ""
    status: str = "NEW"
    lst_check = [False, False, False]
    order_items: dict = field(default_factory=dict)
    added_items: dict = field(default_factory=dict)

class Order(OrderProperties):
    
    def __str__(self):
        return f"{self.id} / {self.status} / {self.destination}\n{self.order_items}"
    
    def order_create(self):
       self.id = random.randint(1, 100)
       self.destination = self.create_description()
       self.generate_items()
       self.lst_check

    def create_description(self):
        return f"Deliver to station #{random.randint(1, 5)}"

    def generate_items(self):
        item = random.choice(list(ItemType))
        amount = random.randint(1, 10)
        self.order_items[item.value] = amount