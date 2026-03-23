from models.department import Department
from enums.navigation import Navigation
from utilities.label_print import label_print
from utilities.clear_console import clear_console

class Post (Department):
    
    label_size = 60

    def __init__(self):
        self.depart_name = Navigation.POST
        self.orders = []
    
    
    def handle_commands(self, command):
        label_print(self.depart_name.value, self.label_size)

        if command == "done":
            return 
        
        if command == "mailbox":
            self.show_mailbox()

        if command.startswith("take"):
            id = int(command.split(" ")[-1])
            print(f"{self.take_order(id)}")
        else:
            print("Unknown command")


    def show_mailbox(self):
       
        label_print(f"{self.depart_name.value} / mailbox", self.label_size)
        for order in self.orders:
            print("|" +f"{order.id} / {order.status} / {order.destination}".center(self.label_size, ' ') + '|')
            print("|" +f"{order.order_items}".center(self.label_size, ' ') + '|')
            print("|" +"-".center(self.label_size, ' ') + '|')

        print("+" + ("-" * self.label_size), end="+\n")


    def add_order(self, order):
        self.orders.append(order)
    

    def take_order(self, id:int):
        index =  self.orders.index(id)
        if 0 <= index < len(self.orders):
            print(index)
            return self.orders.pop(index)
        return None
    

    def get_orders(self):
        return self.orders
    
    #    def check(self, order):
    #      order.check_post = True
    #      print("Check was done!")
    
