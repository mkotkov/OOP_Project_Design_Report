from models.department import Department
from enums.navigation import Navigation

class Post (Department):
          
  def __init__(self):
    self.depart_name = "Post"
    self.orders = []
    
    
  def handle_commands(self, command):
    
    if command == "done":
        return 
    if command == "mailbox":
        self.show_mailbox()

  def show_mailbox(self):
      print("+" + ("-" * 40), end="+\n")
      print("|" +"Mailbox".upper().center(40, ' ') + '|')
      print("+" + ("-" * 40), end="+\n")
      print("|" +f"{self.orders}".center(40, ' ') + '|')
      print("|" +" ".center(40, ' ') + '|')
      print("+" + ("-" * 40), end="+")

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
   
