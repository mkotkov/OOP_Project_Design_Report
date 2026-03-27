import unittest
from unittest.mock import MagicMock, patch

from enums.actions import Actions
from enums.locations import Locations
from game.game import GameController



class TestGameController(unittest.TestCase):

    def setUp(self):
        # 🔹 Mock manager
        self.manager = MagicMock()
        self.manager.location = Locations.POST

        # 🔹 Mock department + controller
        self.department_controller = MagicMock()
        self.department = MagicMock()
        self.department.controller = self.department_controller

        # 🔹 Mock game
        self.game = MagicMock()
        self.game.manager = self.manager
        self.game.departments = {
            Locations.POST: self.department
        }
        self.game.orders = ["order1", "order2"]

        self.controller = GameController(self.game)

    def test_get_current_controller(self):
        controller = self.controller.get_current_controller()
        self.assertEqual(controller, self.department_controller)

    @patch("game.game.clear_console") 
    @patch("game.game.label_print")
    def test_handle_commands_change_location(self, mock_label, mock_clear):
        command = "post"

        self.controller.handle_commands(command)

        self.manager.set_location.assert_called()
        mock_clear.assert_called_once()
        mock_label.assert_called_once()

   
    @patch("builtins.input", return_value=Actions.ORDERS.value)
    @patch("builtins.print")
    def test_navigation_orders(self, mock_print, mock_input):
        self.controller.navigation()
        mock_print.assert_called_with(f"Orders: {self.game.orders}")


    @patch("builtins.input", return_value="test_command")
    def test_navigation_delegates_to_current_controller(self, mock_input):
        self.controller.navigation()
        self.department_controller.handle_commands.assert_called_with("test_command")


if __name__ == "__main__":
    unittest.main()