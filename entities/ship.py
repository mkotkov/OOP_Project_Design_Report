import threading
import time

from core.transport import Transport


class Ship(Transport):
    
    def __init__(self, transport_name="") -> None:
        super().__init__(transport_name)
    
    def order_send(self, station):
        def delivery():
            print(f"Ship {self.transport_id} sent...")
            time.sleep(self.speed)

            for order in self.space:
                station.receive_order(order)

            self.space.clear()
            print(f"Ship {self.transport_id} order was delivered")

        thread = threading.Thread(target=delivery)
        thread.start()