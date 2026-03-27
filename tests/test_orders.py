import unittest
from core.order import Order

class TestOrder(unittest.TestCase):

    def test_order_created(self):
        order = Order()
        order.order_create()
        print("Test_order_create: Order ID = " + f"{order.id}")
        self.assertNotEqual(order.id, 0)

    def test_items_generated(self):
        order = Order()
        order.order_create()
        print("Test_items_generated: ITEMS = " + f"{order.order_items}")
        self.assertTrue(len(order.order_items) > 0)

    def test_amount_positive(self):
        order = Order()
        order.order_create()
        amount = list(order.order_items.values())[0]
        print("Test_amount_positive: ITEMS = " + f"{amount}")
        self.assertGreater(amount, 0)

    def test_lst_check(self):
        order = Order()
        order.order_create()
        amount = sum(order.lst_check)
        print("Test_lst_check before:" + f"{amount}")
        for i in range(len(order.lst_check)):
            order.lst_check[i] = True
        amount = sum(order.lst_check)
        print("Test_lst_check after:" + f"{amount}")
        self.assertEqual(amount, 3)

if __name__ == "__main__":
    unittest.main()