from enums.navigation import DEPARTMENTS, Navigation


class Manager:
    
    def __init__(self, name):
        self.name = name
        self.orders = []
        self._location = Navigation.DEFAULT

    @property
    def location(self):
        return self._location
    
    def set_location(self, location: Navigation):
        
        if location is Navigation.DEFAULT:
            print("+" + ("-" * 40), end="+\n")
            print("|" + Navigation.DEFAULT.value.upper().center(40, ' ') + '|')
            print("+" + ("-" * 40), end="+\n")
            print("|" +" ".center(40, ' ') + '|')
            print("|" +" ".center(40, ' ') + '|')
            print("+" + ("-" * 40), end="+")

        self._location = location
    
    
    def choose_order(self, order):
        self.orders.append(order)

    