import random
import threading
import time

from models.order import Order


class Station():
    def __init__(self, post):
        self.mailbox = post
        self.running = True

    def start(self):
        thread = threading.Thread(target=self.run, daemon=True)
        thread.start()

    def run(self):
        while self.running:
            time.sleep(random.randint(5, 10))

            order = Order()
            order.order_create()

            self.mailbox.add_order(order)
            print("\n New order arrived!")