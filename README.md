# Bookstore OOP Lab

A small Python project for beginners exploring **classes** and **objects**.

## What it includes

- `Book` class – has a title and page count with a `turn_page()` method.
- `Coffee` class – has a size and price, with a `tip()` method that adds to the
  price.

Both classes live under the `lib/` folder, and tests in the `testing/` folder
verify that they work correctly.

## How it works

1. Install and activate the virtual environment:
   ```bash
   pipenv install
   pipenv shell
   ```
2. Run the tests and watch them fail:
   ```bash
   pytest
   ```
   Fix one failure at a time by editing `lib/book.py` or `lib/coffee.py`.
   
3. Once tests pass the classes behave according to their design:
   - A `Book` instance is created with a title and a page count. Calling its
     `turn_page()` method simulates flipping a page.
   - A `Coffee` instance is created with a size and a price. Its `tip()`
     method prints a thank-you message and increases the stored price by one.

> The test files (`testing/book_test.py` and `testing/coffee_test.py`) act as
> executable specifications, documenting these behaviors in code form.

This project is meant to be simple and clear so you can focus on learning
OOP concepts.