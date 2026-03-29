from core.controller import Controller
from core.department import Department
from enums.config import Config
from enums.locations import Locations
from utils.list_print import list_print
from utils.label_print import label_print


class Post (Department):
    def __init__(self, manager_orders) -> None:
        self.manager_orders = manager_orders
        self._local_orders = []
        super().__init__(Locations.POST, PostController)
        
    @property
    def orders(self):
        return self._local_orders

    def add_order(self, order):
        self._local_orders.append(order)

    def take_order(self, id: int):
        for i, order in enumerate(self._local_orders):
            if order.id == id:
                return self._local_orders.pop(i)
    
    def check(self, id: int, orders: list):
        for order in orders:
            if order.id == id:
                order.lst_check[0] = True
                print("Check!")
            else:
                print(f"Order {id} is not fined!")
    
    def show_help(self):
        print("""
        Commands:
        - mailbox           → show all available orders
        - take <order_id>   → take order from mailbox to your manager
        - check <order_id>  → confirm post stage for order
        """)


class PostController(Controller):
   
    def __init__(self, post):
        self.post = post
        self.mailbox = PostMailbox(post.orders)
  
    def handle_commands(self, command):
        label_print(self.post.depart_name.value)
        id: int = 0
        if len(command.split()) > 1:
            id = int(command.split(" ")[-1])

        if command.startswith("check"):
            self.post.check(id, self.post.manager_orders)
        
        elif command == "helpl":
            self.post.show_help()
        
        elif command == "mailbox":
            self.mailbox.show_mailbox()

        elif command.startswith("take"):
            self.post.manager_orders.append(self.post.take_order(id))

        else:
            print("Unknown command")


class PostMailbox:

    def __init__(self, orders) -> None:
        self.depart_name = Locations.POST
        self.orders = orders
        
    def show_mailbox(self):
        label_print(f"{self.depart_name.value} / mailbox", Config.LABELE_SIZE.value)
        list_print(
            self.orders,
            width=Config.LABELE_SIZE.value
        )

