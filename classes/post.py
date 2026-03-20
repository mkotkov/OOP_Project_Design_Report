from models.department import Department
from core.navigation import Navigation

class Post (Department):
          
   def __init__(self):
     self.depart_name = "Post"
     self.mailbox = {}
     
      
   def handle_commands(self, command):
     
     if command == "done":
          return 
     if command == "mailbox":
          self.show_mailbox()
     if command.startswith("choose"):
          self.choose_order()
     # if command == "check":
     #     self.check()

   def show_mailbox(self):
     print("+" + ("-" * 40), end="+\n")
     print("|" +"Mailbox".upper().center(40, ' ') + '|')
     print("+" + ("-" * 40), end="+\n")
     print("|" +" ".center(40, ' ') + '|')
     print("|" +" ".center(40, ' ') + '|')
     print("+" + ("-" * 40), end="+")


   
   def choose_order(self):
     pass
   
#    def check(self, order):
#      order.check_post = True
#      print("Check was done!")
   
