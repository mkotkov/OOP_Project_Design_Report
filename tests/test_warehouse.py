import unittest
from unittest.mock import MagicMock, patch

from entities.warehouse import Warehouse, WarehouseController



class TestWarehouse(unittest.TestCase):

    def setUp(self):

        self.order = MagicMock()
        self.order.id = 1
        self.order.added_items = {}

        self.warehouse = Warehouse([self.order])


    def test_take_item_success(self):
        result = self.warehouse.take_item(1, "Wood", 10)

        self.assertTrue(result)
        self.assertEqual(self.warehouse.storage["Wood"], 40)
        self.assertEqual(self.order.added_items["Wood"], 10)


    def test_take_item_not_enough_resources(self):
        result = self.warehouse.take_item(1, "Wood", 100)

        self.assertFalse(result)
        self.assertEqual(self.warehouse.storage["Wood"], 50)


    def test_take_item_wrong_order(self):
        result = self.warehouse.take_item(999, "Wood", 10)

        self.assertFalse(result)
        self.assertEqual(self.warehouse.storage["Wood"], 50)


class TestWarehouseController(unittest.TestCase):

    def setUp(self):
        self.warehouse = MagicMock()
        self.warehouse.manager_orders = [MagicMock(id=1)]
        self.warehouse.storage = {"Wood": 50}

        self.controller = WarehouseController(self.warehouse)

    @patch("builtins.print")
    def test_show_items(self, mock_print):
        self.controller.handle_commands("items")

        mock_print.assert_any_call("Wood:50")

    @patch("builtins.print")
    def test_add_no_orders(self, mock_print):
        self.warehouse.manager_orders = []

        self.controller.handle_commands("add 1")

        mock_print.assert_called_with("You don't have orders")

    @patch("builtins.print")
    def test_add_invalid_command(self, mock_print):
        self.controller.handle_commands("add abc")

        mock_print.assert_called_with("Invalid command")

    @patch("builtins.input", side_effect=["Wood", "10", "done"])
    def test_add_success(self, mock_input):
        self.warehouse.take_item.return_value = True

        self.controller.handle_commands("add 1")

        self.warehouse.take_item.assert_called_with(1, "Wood", 10)

    @patch("builtins.input", side_effect=["Wood", "10", "done"])
    @patch("builtins.print")
    def test_add_not_enough_resources(self, mock_print, mock_input):
        self.warehouse.take_item.return_value = False

        self.controller.handle_commands("add 1")

        mock_print.assert_any_call("Not enough resources or wrong order")

    @patch("builtins.print")
    def test_unknown_command(self, mock_print):
        self.controller.handle_commands("random")

        mock_print.assert_called_with("Unknown command")


if __name__ == "__main__":
    unittest.main()