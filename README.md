# Python OOP Examples

This repository demonstrates core **Object-Oriented Programming (OOP)** concepts in Python through real-world examples and mini-projects.

---

## Examples Implemented

### 1. Line & Cylinder
A mathematical model using classes to calculate geometric properties.

#### `Line`
- Accepts two coordinate points as tuples.
- Calculates:
  -  **Distance** between points
  -  **Slope** of the line

#### `Cylinder`
- Accepts radius and height
- Calculates:
  - **Volume**
  - **Surface Area**

#### Sample Usage:
```python
c1 = (3, 2)
c2 = (8, 10)
line = Line(c1, c2)
print(line.distance())   # Output: 9.43
print(line.slope())      # Output: 1.6

cylinder = Cylinder(2, 3)
print(cylinder.volume())        # Output: 37.68
print(cylinder.surface_area())  # Output: 94.2
```

---

### 2. Bank Account Simulation
A class-based simulation of basic bank operations using encapsulation.

#### `Bank_Account`
- Create a user account with an owner and starting balance
- Perform:
  - **Deposits**
  - **Withdrawals**
  - **Balance check**
- Includes validation for insufficient funds

#### Sample Usage:
```python
account = Bank_Account("Jose", 100)
print(account)  # Owner: Jose | Balance: 100

account.deposit(50)
account.withdraw(75)
account.withdraw(100)  # Will show "Funds Unavailable"
```

---

## OOP Concepts Covered

- `__init__` Constructor
- Instance & Class Attributes
- Encapsulation and Data Protection
- Custom `__str__` Method
- Real-world simulation via classes and methods

---

## File Structure

```text
├── Bank_Account.py                 # BankAccount class
├── test_bank_account.py           # Test script for BankAccount
├── Line_and_Cylinder.py           # Line and Cylinder classes
├── Sample_output_Bank_Account.png # Output screenshot
├── Sample_output.png              # Line & Cylinder output screenshot
```

---

## About

This repository is part of my learning path toward **automation using Python** for validation and testing roles. Each example reflects gradual progress in mastering OOP and scripting for real-world applications.

Feel free to follow the repo for updates on more Python examples coming soon!
