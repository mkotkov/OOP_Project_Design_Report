# OOP Project Design Report
**Students**: [Your Name]
**Project Title**: [Project Title]
**Date:** [Date]

## 1. Introduction
This section provides a brief overview of the project.
Describe in 1–2 paragraphs what your project is about, the context or problem it addresses, and its main purpose.
Also list the main features your program will implement.

<!-- ## Example:
This project simulates a simple banking application. It allows users to create accounts, deposit and withdraw money, and transfer funds between accounts. The main features are account creation, transaction logging, and balance tracking. -->

 
## 2. Class Design
In this section, describe the classes in your project and how they interact.
Provide a table or diagram if possible.

List of Classes: Present all classes with a short description of their responsibility.
Relationships: Explain inheritance (which classes are parents/children) and collaborations (which classes use others).
Responsibilities: Clarify the role of each class in the system.
Example:

Account – abstract base class, defines common interface for accounts.
SavingsAccount – subclass, adds interest calculation.
CheckingAccount – subclass, supports overdraft.
Transaction – represents a money movement between accounts.
 
## 3. Application of OOP Principles
Explain how you applied the four main OOP principles in your project.

Encapsulation: Which attributes are hidden? Where do you use getters, setters, or properties?
Inheritance: Which classes inherit from others? What is reused?
Polymorphism: Which methods are overridden? How do different objects share the same interface?
Abstraction: Did you use abstract base classes or interfaces? Why?
 
## 4. Use of Design Patterns
Indicate which design pattern(s) you used and justify your choice.
Explain briefly how the pattern helps your project.

<!-- Example:
The Factory pattern is used to create different types of accounts (SavingsAccount, CheckingAccount) without exposing the creation logic to the client code. This makes the program more flexible if new account types are added in the future. -->



## 5. SOLID Principles
Describe where your project follows SOLID principles.
Choose at least two and explain briefly.

<!-- Example:

Single Responsibility Principle: The Transaction class only manages transaction data, not account logic.
Open/Closed Principle: New account types can be added without modifying the existing Account base class. -->
 
## 6. Testing Strategy
Explain how you tested your project.

Which functions or behaviors did you test?
Which testing framework did you use (e.g., unittest, pytest)?
Provide examples of test cases if possible.


## 7. Challenges and Design Decisions
Reflect on the main difficulties you faced during the project.
Mention design choices or trade-offs you made, such as simplifying functionality or choosing one pattern over another.

<!-- Example:
One challenge was deciding whether to implement interest calculation as part of the SavingsAccount class or as a separate strategy. I chose to keep it in the class to reduce complexity, although this makes extension harder in the future. -->



## 8. Conclusion
Summarize the key strengths of your project and what you would improve with more time.
This is your opportunity to highlight what you are proud of and what you learned.




