# OOP Fundamentals (2nd Semester Practical)

A practice file covering the core pillars of object-oriented programming in Python, with one small class for each idea.

## Concepts covered

| Class                     | Concept                  | What it demonstrates                                                                 |
| ------------------------- | ------------------------ | ------------------------------------------------------------------------------------ |
| `Employee`                | Classes & objects        | Constructor, instance attributes and a `display()` method                            |
| `Wallet`                  | Encapsulation            | Private attribute `__balance`, controlled access via `add_money()` / `show_balance()` |
| `Animal` → `Dog`          | Inheritance              | Subclassing, `super().__init__()`, adding behaviour (`bark`) on top of `eat`          |
| `Point`                   | Magic (dunder) methods   | `__str__` for readable output and `__add__` for operator overloading                 |
| `InvalidAgeError`, `Student` | Exception handling    | Custom exception class, `try` / `except` / `finally`, age validation (0 – 100)        |

## Run

The file only defines classes, so import it to experiment:

```python
from oop_concepts import Wallet, Dog

wallet = Wallet(100)
wallet.add_money(50)
print(wallet.show_balance())   # 150

Dog("Rex").bark()              # Rex says woof!
```

```bash
cd oop-fundamentals
python
```

## Review notes (next steps)

`Wallet`, `Animal` and `Dog` work as intended. The remaining classes have small bugs worth fixing:

- **`Employee.display()`** prints the value twice (`Ali : Ali`) because the label and the value both use `self.name`, `self.designation` and `self.salary`. Use text labels such as `f"Name : {self.name}"`.
- **`Point.__add__(self, x, y)`** has the wrong signature — `+` passes a single `other` object. It should be `__add__(self, other)` and return `Point(self.x + other.x, self.y + other.y)`.
- **`Student`** uses a bare `raise`, which raises `RuntimeError: No active exception to reraise` instead of `InvalidAgeError`. Use `raise InvalidAgeError(...)`, and move the success/failure messages out of `finally` so they are not printed on every call.

## Folder contents

```
oop-fundamentals/
├── README.md
└── oop_concepts.py
```
