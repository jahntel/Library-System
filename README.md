# Smart Library System

This is a Python package implementing a simple library system using advanced Python features: OOP, dunder methods, decorators, closures, and packaging. No external database is used; data is managed in-memory.

## Structure
- `core.py`: Contains `Book` and `Library` classes.
- `utils.py`: Contains decorators and closures.
- `__init__.py`: Exposes main classes and functions.
- `__main__.py`: Entry point for demo.

## How to Run
Run `python -m library_system` to see a demonstration.

## MRO Analysis
If we create a `DigitalBook` class that inherits from both `Book` (from this package) and a hypothetical `Software` class:

```python
class Software:
    pass

class DigitalBook(Book, Software):
    pass
