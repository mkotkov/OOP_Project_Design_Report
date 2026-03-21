class Item:
    def __init__(self, item_type, base_price, weight):
        self.type = item_type
        self.base_price = base_price
        self.weight = weight

    def __str__(self):
        return self.type.value