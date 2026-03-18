from models.department import Department
from models.commands import Navigation

class Post (Department):
          
   def __init__(self):
     self.depart_name = "Post"
      
   def handle_commands(self, command):
          if command == "done":
              return
          if command == "mailbox":
               self.show_mailbox()
          if command.startswith("choose"):
               self.choose_order()

   def show_mailbox(self):
        print("Mailbox:")
   
   def choose_order(self):
        pass
   
