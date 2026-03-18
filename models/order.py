from dataclasses import dataclass

@dataclass
class OrderPropertys:
    id: int
    reward: int
    destination: str


class Order(OrderPropertys):
    cargo_type = ""
    amount = 0
    space_required = 0
    status = 0

    def __init__(self, deadline):
        self.deadline = deadline

    def is_expired(self):
        del self