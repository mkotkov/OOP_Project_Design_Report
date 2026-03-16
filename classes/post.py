from .department import Department

class Post (Department):
          
   def __init__(self):
        pass
      
   def handle_post_commands(self):

         command = input("post> ")

         if command == "mailbox":
            self.show_mailbox()

         elif command.startswith("choose"):
            self.choose_order()

   def show_mailbox(self):
        pass
   
   def choose_order(self):
        pass
   
