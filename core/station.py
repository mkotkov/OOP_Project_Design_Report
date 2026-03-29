import random
import threading
import time

from core.order import Order

class Station():
    def __init__(self, post, game_state):
        self.post = post
        self.running = True
        self.game_state = game_state

    def start(self):
        thread = threading.Thread(target=self.run, daemon=True)
        thread.start()

    def run(self):
        while self.running:

            time.sleep(random.randint(5, 10))

            order = Order()
            order.order_create()

            self.post.add_order(order)
    
    def receive_order(self, order):
        print(f"Station received order {order.id}")

        if order.order_items == order.added_items and all(order.lst_check):
            self.game_state.completed_orders += 1
            print("Order completed successfully")
        else:
            self.game_state.failed_orders += 1
            print("Order failed")