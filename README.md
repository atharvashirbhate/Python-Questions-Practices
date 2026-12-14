# Python Programming Exercises

## Overview

This repository contains 10 beginner-level Python exercises. The
programs cover Python built-in functions, object identity, memory size,
arithmetic operations, user input, type conversion, and string
concatenation.

## Exercise List

  -----------------------------------------------------------------------
  File                    Topic                   What it demonstrates
  ----------------------- ----------------------- -----------------------
  `Question1.py`          `type()` and `id()`     Displays a variable's
                                                  value, data type, and
                                                  identity (ID).

  `Question2.py`          Object identity         Compares the IDs of two
                                                  integer variables and
                                                  two separate lists.

  `Question3.py`          `id()` function         Displays the IDs of two
                                                  variables holding the
                                                  same integer value and
                                                  compares them.

  `Question4.py`          `sys.getsizeof()`       Displays the memory
                                                  size of an integer,
                                                  string, and list.

  `Question5.py`          Integer object reuse    Predicts and
                                                  demonstrates the
                                                  identity comparison of
                                                  two variables assigned
                                                  `10`.

  `Question6.py`          Arithmetic operations   Accepts two numbers and
                                                  displays addition,
                                                  subtraction,
                                                  multiplication, and
                                                  division. It checks for
                                                  division by zero.

  `Question7.py`          Input and type          Shows that `input()`
                          conversion              returns a string and
                                                  converts the input to
                                                  an integer using
                                                  `int()`.

  `Question8.py`          `input()` and `type()`  Displays the data type
                                                  returned by `input()`.

  `Question9.py`          User input and          Accepts a user's name
                          calculation             and age, then displays
                                                  the age they will turn
                                                  next year.

  `Question10.py`         String concatenation    Compares joining two
                          and addition            strings with adding two
                                                  integers.
  -----------------------------------------------------------------------

## Requirements

-   Python 3.x
-   A terminal or code editor that can run Python files

No third-party Python packages are required. `Question4.py` uses
Python's built-in `sys` module.

## How to Run

1.  Download or clone this repository.

2.  Open a terminal in the folder containing the files.

3.  Run any exercise using Python. For example:

    ``` bash
    python Question1.py
    ```

4.  Replace `Question1.py` with `Question2.py` through `Question10.py`
    to run the other exercises.

On some Windows installations, you may need to use:

``` bash
py Question1.py
```

## Concepts Covered

-   Variables and built-in functions: `type()` and `id()`
-   Object identity and references
-   Mutable lists and immutable integers
-   Object memory size with `sys.getsizeof()`
-   Arithmetic operators: `+`, `-`, `*`, `/`
-   Reading input with `input()`
-   Type conversion with `int()` and `float()`
-   Conditional statements
-   String concatenation

## Notes

-   The numeric IDs returned by `id()` are runtime-specific. They can
    differ between Python runs and environments. The important point in
    these exercises is whether two variables refer to the same object,
    as tested with `id(a) == id(b)`.
-   `sys.getsizeof()` reports the size of an object in the current
    Python implementation. The displayed sizes can vary by Python
    version, implementation, and platform.
-   Python commonly reuses some small integer objects, which explains
    why the identity comparison in the small-integer examples may be
    `True`. Do not use `is` or `id()` to compare numeric values; use
    `==` for value equality.
-   `input()` returns text (`str`). Convert it to `int` or `float` when
    numeric input is required.
-   `Question6.py` checks whether the second number is zero before
    performing division.

## Author

Add your name and any course, class, or assignment details here.
