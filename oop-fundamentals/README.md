# OOP Fundamentals (2nd Semester Practical)

A practice file covering the core ideas of object-oriented programming in Python, with one small class for each concept.

## Concepts covered

| Class                        | Concept                | What it demonstrates                                                                  |
| ---------------------------- | ---------------------- | ------------------------------------------------------------------------------------- |
| `Employee`                   | Classes & objects      | Constructor, instance attributes and a `display()` method                             |
| `Wallet`                     | Encapsulation          | Private attribute `__balance`, controlled access via `add_money()` / `show_balance()` |
| `Animal` → `Dog`             | Inheritance            | Subclassing, `super().__init__()`, adding behaviour (`bark`) on top of `eat`          |
| `Point`                      | Magic (dunder) methods | `__str__` for readable output and `__add__` for operator overloading                  |
| `InvalidAgeError`, `Student` | Exception handling     | Custom exception class, `try` / `except` / `finally`, age validation (0 – 100)        |

## Example usage

The file only defines classes, so import it to try them out:

```python
from oop_concepts import Employee, Wallet, Dog, Point, Student

Employee("Ali", "Developer", 100000).display()
# Name : Ali
# Designation : Developer
# Salary : 100000

wallet = Wallet(100)
wallet.add_money(50)
print(wallet.show_balance())      # 150

Dog("Rex").bark()                 # Rex says woof!

print(Point(1, 2) + Point(3, 4))  # 4 and 6

Student("Tom", 150)
# age must be between 0 and 100
# age check finished
```

```bash
cd oop-fundamentals
python
```

## Folder contents

```
oop-fundamentals/
├── README.md
└── oop_concepts.py
```
