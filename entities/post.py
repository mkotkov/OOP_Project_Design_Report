from core.controller import Controller
from core.department import Department
from enums.config import Config
from enums.locations import Locations
from utils.label_print import label_print


class Post (Department):
    def __init__(self, manager_orders) -> None:
        self.manager_orders = manager_orders
        self.orders = []
        tmp = PostController
        super().__init__(Locations.POST, tmp)
        
    @property
    def get_orders(self):
        return self.orders

    def add_order(self, order):
        self.orders.append(order)

    def take_order(self, id: int):
        for i, order in enumerate(self.orders):
            if order.id == id:
                return self.orders.pop(i)
    
    def check(self, id: int, orders: list):
        for order in orders:
            if order.id == id:
                order.lst_check[0] = True


class PostController(Controller):
   
    def __init__(self, post):
        self.post = post
        self.mailbox = PostMailbox(post.orders)
  
    def handle_commands(self, command):
        label_print(self.post.depart_name.value)
        id = int(command.split(" ")[-1])

        if command.startswith("check"):
            id = int(command.split(" ")[-1])
            self.post.check(id, self.post.manager_orders)

        elif command == "mailbox":
            self.mailbox.show_mailbox()

        elif command.startswith("take"):
            id = int(command.split(" ")[-1])
            self.post.manager_orders.append(self.post.take_order(id))

        else:
            print("Unknown command")


class PostMailbox:

    def __init__(self, orders) -> None:
        self.depart_name = Locations.POST
        self.cmd = PostController
        self.orders = orders
        
    def show_mailbox(self):
        label_print(f"{self.depart_name.value} / mailbox", Config.LABELE_SIZE.value)
        for order in self.orders:
            print("|" +f"{order.id} / {order.status} / {order.destination}".center(Config.LABELE_SIZE.value, ' ') + '|')
            print("|" +f"{order.order_items}".center(Config.LABELE_SIZE.value, ' ') + '|')
            print("|" +"-".center(Config.LABELE_SIZE.value, ' ') + '|')
        print("+" + ("-" * Config.LABELE_SIZE.value), end="+\n")