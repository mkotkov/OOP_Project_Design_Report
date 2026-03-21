class Warehouse:
    def __init__(self):
        self.storage = {
            "Wood": 50,
            "Stone": 50,
            "Iron": 50
        }

    def take_item(self, item, amount):
        if self.storage.get(item, 0) >= amount:
            self.storage[item] -= amount
            return True
        return False