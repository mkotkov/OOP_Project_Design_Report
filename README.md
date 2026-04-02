# Logistics simulation game
### OOP Project Design Report

**Student**: Maksym Kotkov
**Project Title**: Order Manager
**Date:** Spring 2026

## 1. Introduction

This project is a console-based logistics simulation in Python using OOP principles. It models a resource delivery system where orders are created and processed through departments like Post, Warehouse, Port, and Station, while the player manages order flow indirectly.

### 1.1. Scenario 
The simulation represents a simplified logistics pipeline: orders are generated, resources are transferred between departments, and final delivery occurs at the Station. It demonstrates task distribution and interaction between system components.

### 1.2. Target Users 
Designed for entertainment, learning OOP, and demonstrating a basic resource management system.

### 1.3. Technologies Used 
Python, OOP, MVC-like separation, controllers, dataclasses, enums, threading, random and validation.

## 2. Class Design

The system is built around several core components. 
![alt text](image.png)

Lclass Game / class GameState– controls overall game flow and stores global state (orders count, completed/failed orders, reputation); also holds references to all departments, manager orders, and controller.

- `class Order` – represents a delivery request with id, destination, status, and order items; includes methods for generating items and creating descriptions.
- `class Department` – abstract base (ABC) that defines a common interface; every department has a name, a controller, and can process orders.
- `class Post` – handles incoming orders by receiving and storing them; supports adding, taking, and checking orders.
- `class Warehouse` – stores resources `{Wood, Stone, Iron}` and validates whether an order can be fulfilled.
- `class Port` – prepares orders for shipment and creates transport units for delivery.
- `class Station` – generates and appends orders, acts as the final delivery point, and processes incoming shipments.
- `class Controllers` – manage interaction logic; `GameController` handles global commands and navigation between departments, while PostController processes user commands for Post and interacts with the mailbox.
- `class PostMailbox /  class Dock` – intermediate layer, provides visualization (e.g., showing mailbox contents).


### 2.1. Relationships (Simplified)

```
        Game  
        ├── Post  
        ├── Warehouse  
        ├── Port  ── Ship 
        └── Station 
        Order → flows through all departments
```

### 2.2. Design Decisions 

Separation of concerns is achieved through delineation of responsibilities: departments handle the core logic, while controllers manage user interactions. The system uses an abstract base approach instead of strict inheritance, making it more flexible and easier to extend. This design introduces additional complexity due to the separation between controllers and departments, but in return provides better scalability and readability.

## 3. Application of OOP Principles

### 3.1. Encapsulation

Each class hides its internal state and exposes only necessary methods.
```
    class Post:
        def __init__(self):
                self._orders = []
    ...
        def add_order(self, order):
                self._orders.append(order)
    …
```
Orders cannot be modified directly from outside.

### 3.2. Abstraction (using Abstract Base Classes)

Abstraction in the project is implemented using Python’s ABC module.

```

from abc import ABC, abstractmethod

class Controller(ABC):

    @abstractmethod
    def handle_commands(self, command: str):
       		 ...
```

This allows different departments to implement behaviour independently.


### 3.3. Polymorphism (based on abstraction)

Polymorphism is achieved through the abstract Controller interface. Different controllers implement the same method in their own way:

```
class GameController(Controller):
    def handle_commands(self, command: str):
    # global commands
    ...

class PostController(Controller):
    def handle_commands(self, command: str):
    # post-specific commands
    ...
```

The system does not need to know which specific controller is used — it only relies on the abstract interface.


### 3.4.Inheritance

Inheritance is used to extend the abstract base class:
```
- class Controller(ABC) → class GameController(Controller)
- class Department (ABC) → class Port (Controller)
- class Transport (ABC) → class Ship (Controller)
…
```
This allows reuse of a common structure while keeping implementations independent.


## 4. Use of Design Patterns

This project uses several design patterns to improve structure and flexibility.

**MVC pattern**
A variation of the MVC pattern is used by separating user interaction from core logic through controllers like GameController and PostController. This allows input handling to change without affecting the main system.

**Strategy-like approach**
The project also applies a Strategy-like approach using the abstract Controller class. Different controllers implement the same method (handle_commands) in their own way, which makes it easy to switch behavior without changing other parts of the code.

**Facade**
In addition, the Game class works similarly to a Facade, acting as a central point that connects all components and hides internal complexity.

Overall, these patterns make the code more modular, flexible, and easier to extend.
 

## 5. SOLID Principles

This project follows several SOLID principles to keep the code clean and maintainable.

**Single Responsibility Principle**
The Single Responsibility Principle is applied by giving each class a clear role. For example, Order only stores data, departments process orders, and controllers handle user input. This makes the system easier to understand and change.

**Open/Closed Principle**
The Open/Closed Principle is also used. New departments or controllers can be added without changing existing code, since they follow the same structure or inherit from the base Controller class.

**Liskov Substitution Principle**
The project also reflects the Liskov Substitution Principle, because all controllers share the same interface and can be used interchangeably without breaking the program.
Overall, this approach makes the system more flexible and easier to extend.


## 6. Testing Strategy

The project was tested using a combination of manual testing and unit tests.
Core functionalities that were tested include order creation, item generation, and validation of order data. Automated tests were written using the unittest framework to verify that orders are created correctly and contain valid values.

Example of test cases for the Order class:
```
    import unittest
    from core.order import Order

    class TestOrder(unittest.TestCase):
        def test_order_created(self):
                order = Order()
                order.order_create()
                print("Test_order_create: Order ID = " + f"{order.id}")
                self.assertNotEqual(order.id, 0)
        ...
    if __name__ == "__main__":
        unittest.main()
```

Manual testing was also used to simulate real user interaction by entering commands and observing system behavior. This helped identify logical issues that are harder to catch with unit tests alone.

Overall, this approach ensures that both individual components and the system as a whole work as expected.

## 7. Challenges and Design Decisions

During the project, one of the main challenges was balancing simplicity and flexibility in the system design. For example, I had to decide whether to keep all order processing logic inside department classes or to delegate some responsibilities to separate controllers. I chose to use controllers to handle interactions, which increased the complexity slightly but improved scalability and readability.

Another trade-off involved using abstract base classes (ABCs) instead of strict inheritance. This allowed more flexibility for future extensions, though it required writing more boilerplate code.

Finally, some functionality, like automatically generating items for orders, was simplified. This made the program less realistic, but it was easier to develop and test without errors.

## 8. Conclusion

This project demonstrates how even a relatively simple simulation can be organized using object-oriented programming to more closely resemble real-world systems. Instead of placing all the logic in one place, the structure is divided into parts, each with a clear role. The data layer is represented by classes such as Order and GameState, which store the current system state. The core logic is handled by various sections, each responsible for its own part of the process, while controllers act as an interaction layer, linking user input to the core logic.
Although the project itself is not very large, I tried to create a system that is close to real-world. The code is divided into layers, making it easier to understand and extend. I tried to make each component relatively independent, which enhances modularity, and responsibilities are clearly separated, so changes to one part of the system are less likely to disrupt others.

