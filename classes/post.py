from models.department import Department
from enums.navigation import Navigation
from utilities.clear_console import clear_console

class Post (Department):
          
  def __init__(self):
    self.depart_name = Navigation.POST
    self.orders = []
    
    
  def handle_commands(self, command):
    clear_console() 
    if command == "done":
        return 
    if command == "mailbox":
        self.show_mailbox()
    else:
       print("Unknown command")

  def show_mailbox(self):
      print("+" + ("-" * 60), end="+\n")
      print("|" + f"{self.depart_name.value}/Mailbox".upper().center(60, ' ') + '|')
      print("+" + ("-" * 60), end="+\n")
      for order in self.orders:
        print("|" +f"{order.id} / {order.destination} / {order.destination}".center(60, ' ') + '|')
        print("|" +f"{order.order_items}".center(60, ' ') + '|')
        print("|" +"-".center(60, ' ') + '|')
      print("|" +" ".center(60, ' ') + '|')
      print("+" + ("-" * 60), end="+\n")

  def add_order(self, order):
      self.orders.append(order)
  
  def take_order(self, index):
      if 0 <= index < len(self.orders):
          return self.orders.pop(index)
      return None
  
  def get_orders(self):
      return self.orders
  
#    def check(self, order):
#      order.check_post = True
#      print("Check was done!")
   
