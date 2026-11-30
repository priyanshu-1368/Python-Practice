# Python Practice

A comprehensive collection of Python practice programs, structured lab exercises, data structure implementations, algorithmic problems, and Object-Oriented Programming (OOP) projects developed by [priyanshu-1368](https://github.com/priyanshu-1368) in the [Python-Practice](https://github.com/priyanshu-1368/Python-Practice) repository.

---

## Overview

This repository serves as a progressive learning track for Python programming, spanning basic console I/O and conditional control flow to built-in data structures, custom functions (`*args`, `**kwargs`, higher-order functions, recursion), interactive menu-driven tasks, algorithmic pattern printing, and Object-Oriented Programming concepts—including classes, objects, constructors (`__init__`), instance methods, single and multi-level inheritance, `super().__init__()`, and method chaining.

The curriculum aligns with practical coursework completed through **red & white multimedia education**, focusing on hands-on fundamentals, data type manipulation, computational logic, and object-oriented design.

---

## Repository Structure

```text
Python-Practice/
├── Basics/
│   ├── 2integer_input.py
│   ├── Voter eligible.py
│   ├── age data.py
│   ├── compare_numbers.py
│   ├── divisibility_check.py
│   ├── even_and_divisable_by_3.py
│   ├── even_numbers.py
│   ├── first.py
│   ├── input_until_zero.py
│   ├── isProgram.py
│   ├── larger_or_equal2.py
│   ├── multiples_of_five.py
│   ├── odd_numbers.py
│   ├── positive_or_negative.py
│   ├── reverse_countdown.py
│   ├── square_numbers.py
│   └── temperature input.py
├── Datatypes in Detail/
│   ├── Lab Work - 5.1/
│   │   ├── F-String Variables.py
│   │   ├── Find, Replace & Count.py
│   │   ├── Input & Formatting.py
│   │   ├── Palindrome Check.py
│   │   ├── Split & Join.py
│   │   ├── String Cases.py
│   │   └── String Checking & Cleanup.py
│   ├── Lab Work - 5.2/
│   │   ├── List Comprehensions.py
│   │   ├── List Operations.py
│   │   ├── List vs Tuple.py
│   │   └── Tuple Basics and Mutability.py
│   └── Lab Work - 5.3/
│       ├── Constructing Dictionaries.py
│       ├── Deleting with.py
│       ├── Dictionary Manipulation.py
│       ├── Mathematical Set Operations.py
│       ├── Set Operations.py
│       └── Type Conversion (Casting).py
├── Extra Tasks/
│   ├── Order System.py
│   ├── Rock, Paper and Scissor.py
│   ├── Telecom Calling System.py
│   ├── Triangle sides.py
│   └── XY coordinate system.py
├── Function, Array & Sorting/
│   ├── Geometric Series.py
│   ├── Lab Work - 7.1/
│   │   ├── Area of Rectangle with Docstring.py
│   │   ├── Built-in Functions.py
│   │   ├── Character Frequency Dictionary.py
│   │   ├── Check Employee Attributes using kwargs.py
│   │   ├── Factorial UDF.py
│   │   ├── Fibonacci Sequence with Docstring.py
│   │   ├── Filter Strings and Numbers using args.py
│   │   ├── Higher-Order Function for Cube.py
│   │   ├── List Operations.py
│   │   ├── Person Description using kwargs.py
│   │   ├── Print Student Names using args.py
│   │   ├── Square List using List Comprehension.py
│   │   └── Sum and Product using args.py
│   └── Lab Work - 7.2/
│       ├── Area and Perimeter of Rectangle.py
│       ├── Separate Words by Starting Letter.PY
│       ├── Split Vowels and Consonants from String.py
│       └── Square and Cube Tuple.py
├── OOP Concepts/
│   ├── Class & object/
│   │   ├── car_class.py
│   │   ├── cricket_player_class.py
│   │   ├── electronic_device_class.py
│   │   ├── fashion_product_class.py
│   │   ├── flight_class.py
│   │   ├── football_player_class.py
│   │   ├── game_class.py
│   │   ├── hospital_class.py
│   │   ├── movie_class.py
│   │   ├── online_order_class.py
│   │   ├── pharmacy_class.py
│   │   ├── product_class.py
│   │   ├── restaurant_class.py
│   │   ├── series_class.py
│   │   ├── train_class.py
│   │   └── wedding_class.py
│   └── Inheritance/
│       ├── bank_account.py
│       ├── employee_salary.py
│       ├── family_details.py
│       ├── school_student.py
│       └── vehicle_system.py
├── Patterns/
│   ├── Pattern 1.py
│   ├── right angled triangle 2.py
│   ├── right angled triangle 3.py
│   └── right angled triangle.py
└── README.md
```

---

## Detailed Directory Breakdown

### 1. Basics

The `Basics/` directory contains 17 introductory scripts focusing on core Python syntax, conditional branching, comparison logic, and fundamental iterative constructs:

| Script Name | Concepts Covered | Summary |
| :--- | :--- | :--- |
| `2integer_input.py` | `input()`, `int()`, `if-else` | Takes two integers and evaluates numerical equality. |
| `Voter eligible.py` | Relational operators, `if-else` | Evaluates whether a user is at least 18 years old to determine voting eligibility. |
| `age data.py` | Multi-way branching (`elif`) | Categorizes ages into invalid, child (1–12), teenager (13–19), adult (20–59), and senior citizen (60+). |
| `compare_numbers.py` | Relational & logical operators | Performs extensive multi-variable comparison (equality and inequality) across 4 numbers (`a`, `b`, `c`, `d`). |
| `divisibility_check.py` | `for` loop, modulo (`%`), nested conditions | Evaluates divisibility by 2, 3, or both across numbers 1 through 50. |
| `even_and_divisable_by_3.py` | Modulo operator, compound logic | Checks whether an input number satisfies divisibility by 3 and even number conditions. |
| `even_numbers.py` | `while` loop, incrementation | Generates and prints even numbers from 2 up to 50. |
| `first.py` | String variables, formatted output | Displays foundational institution mission, vision, and core values. |
| `input_until_zero.py` | Sentinel loop (`while True`), `break` | Continuously prompts for user input until the sentinel value `0` is entered. |
| `isProgram.py` | String methods (`lower()`, `index()`) | Demonstrates substring search and case manipulation. |
| `larger_or_equal2.py` | Sign determination | Assigns binary indicator values based on non-negative thresholding (`>= 0`). |
| `multiples_of_five.py` | Step iteration (`range(start, stop, step)`) | Iterates through multiples of 5 from 5 up to 50. |
| `odd_numbers.py` | Modulo filtering | Filters and displays odd integers in the interval [1, 20]. |
| `positive_or_negative.py` | Floating-point conversion, branching | Classifies floating-point inputs as positive or negative. |
| `reverse_countdown.py` | Negative step ranges | Produces a reverse numerical countdown from 10 to 1. |
| `square_numbers.py` | Exponentiation / arithmetic multiplication | Calculates and prints square numbers from 1 to 10. |
| `temperature input.py` | Celsius temperature thresholds | Maps Celsius temperatures into distinct qualitative weather descriptors. |

---

### 2. Datatypes in Detail

This module explores Python built-in data types through progressive laboratory assignments:

#### Lab Work - 5.1: Strings & String Manipulation
* **`F-String Variables.py`**: Formatted string literals (`f"..."`) incorporating variable expressions and price formatting.
* **`Find, Replace & Count.py`**: Practical application of substring search with `.find()`, replacement with `.replace()`, and frequency analysis via `.count()`.
* **`Input & Formatting.py`**: Dynamic user input capture and formatted personalized greeting output.
* **`Palindrome Check.py`**: String reversal via step slicing (`[::-1]`) and boolean equality validation.
* **`Split & Join.py`**: Delimiter-based splitting (`.split(",")`), argument unpacking (`*words, sep=" "`), and line-by-line parsing (`.splitlines()`).
* **`String Cases.py`**: Text transformation utilizing `.upper()`, `.lower()`, and `.title()`.
* **`String Checking & Cleanup.py`**: Boundary verification (`.startswith()`, `.endswith()`), character cleaning using list comprehension and `.isalpha()`, and string slicing.

#### Lab Work - 5.2: Lists & Tuples
* **`List Comprehensions.py`**: Concise syntax for generating numerical squares, filtering even numbers, and lowercasing string sequences.
* **`List Operations.py`**: Indexing, negative indexing, `.append()`, item deletion with `.remove()`, in-place ordering with `.sort()`, and reversal via `.reverse()`.
* **`List vs Tuple.py`**: Direct contrast of mutable sequence reassignment versus immutable collections.
* **`Tuple Basics and Mutability.py`**: Index access within tuples alongside explicit conceptual documentation regarding object mutability.

#### Lab Work - 5.3: Dictionaries & Sets
* **`Constructing Dictionaries.py`**: Pairing parallel key and value lists dynamically using `zip()` inside `dict()`.
* **`Deleting with.py`**: Explicit item removal from collections using the `del` statement.
* **`Dictionary Manipulation.py`**: Key and value extraction (`.keys()`, `.values()`), adding new pairs, updating existing records, and key removal.
* **`Mathematical Set Operations.py`**: Set algebra operations including union (`.union()`), intersection (`.intersection()`), and difference (`.difference()`).
* **`Set Operations.py`**: Element addition (`.add()`), removal (`.remove()`), and constant-time membership testing (`in`).
* **`Type Conversion (Casting).py`**: Type casting between strings, integers, lists, tuples, and pairing lists to dictionaries.

---

### 3. Extra Tasks

The `Extra Tasks/` directory contains 5 supplementary procedural programs covering structural pattern matching (`match-case`), interactive game loops, and geometric/coordinate classification:

| Script Name | Concepts Covered | Summary |
| :--- | :--- | :--- |
| `Order System.py` | Nested `match-case`, `input()`, `int()` | Implements a two-level fast-food ordering menu for sandwiches, pizzas, and burgers with invalid-input handling. |
| `Rock, Paper and Scissor.py` | `random` module, `while True`, lists, `.capitalize()` | Runs an interactive Rock, Paper, Scissor game against a bot with a 3-life counter and game-over loop exit. |
| `Telecom Calling System.py` | Nested `match-case`, IVR menu routing | Simulates a multilingual telecom customer care system supporting English, Hindi, and Gujarati service menus. |
| `Triangle sides.py` | `float()`, chained equality, `if-elif-else` | Classifies a triangle as equilateral, isosceles, or scalene from three user-entered side lengths. |
| `XY coordinate system.py` | `float()`, compound boolean logic (`and`) | Determines which quadrant (1–4) a Cartesian `(x, y)` point belongs to, or whether it lies on the axes. |

---

### 4. Function, Array & Sorting

This directory contains 18 scripts dedicated to recursion, user-defined functions (UDFs), built-in sequence operations, docstrings, `*args`/`**kwargs`, higher-order functions, and multi-value returns:

#### Root Script
| Script Name | Concepts Covered | Summary |
| :--- | :--- | :--- |
| `Geometric Series.py` | Recursion, `for` loop, exponentiation (`**`), zero-division check | Calculates the geometric series sum (`1/x^i`) recursively via `geo_sum(x, n)` and iteratively with step-by-step totals. |

#### Lab Work - 7.1: Functions, Docstrings, `*args`, `**kwargs` & Higher-Order Functions
| Script Name | Concepts Covered | Summary |
| :--- | :--- | :--- |
| `Area of Rectangle with Docstring.py` | UDF, docstrings (`__doc__`), return values | Defines `calculate_area(length, width)` with a full docstring, prints `__doc__`, and computes a rectangle's area. |
| `Built-in Functions.py` | `type()`, `len()`, `max()`, `min()`, `sum()`, `sorted()` | Demonstrates core Python built-in sequence functions on a list of integers. |
| `Character Frequency Dictionary.py` | UDF, dictionaries, `.get()` | Counts character occurrences in a string and returns a frequency dictionary. |
| `Check Employee Attributes using kwargs.py` | `**kwargs`, list comprehension, membership check | Validates required employee attributes (`name`, `department`, `salary`) and reports missing fields or prints all details. |
| `Factorial UDF.py` | UDF, `for` loop, negative-input guard | Computes the iterative factorial of a non-negative integer and returns `None` for negative values. |
| `Fibonacci Sequence with Docstring.py` | UDF, docstrings (`__doc__`), `while` loop, tuple unpacking | Generates a list of Fibonacci numbers up to a given limit and prints the function's docstring. |
| `Filter Strings and Numbers using args.py` | `*args`, `isinstance()`, tuple return | Separates mixed positional arguments into a tuple of strings and a tuple of numeric values (`int`/`float`). |
| `Higher-Order Function for Cube.py` | Higher-order functions, list comprehension | Passes `calculate_cube` as a callback into `process_list(func, numbers)` to cube each element in a list. |
| `List Operations.py` | UDF, `sum()`, `max()`, `min()`, tuple unpacking | Returns the sum, maximum, and minimum of a numeric list from a single function call. |
| `Person Description using kwargs.py` | `**kwargs`, `.items()`, `.capitalize()` | Prints arbitrary person attributes passed as keyword arguments with capitalized labels. |
| `Print Student Names using args.py` | `*args`, empty-argument check, `for` loop | Displays all student names passed as positional arguments, or reports an empty list when none are supplied. |
| `Square List using List Comprehension.py` | UDF, list comprehension, exponentiation | Returns a new list containing the square of every number in the input list. |
| `Sum and Product using args.py` | `*args`, accumulators, multiple return values | Computes and returns both the sum and product of variable numeric positional arguments. |

#### Lab Work - 7.2: Multi-Value Returns & String/Word Processing
| Script Name | Concepts Covered | Summary |
| :--- | :--- | :--- |
| `Area and Perimeter of Rectangle.py` | UDF, multiple return values, tuple unpacking | Computes and returns both the area and perimeter of a rectangle. |
| `Separate Words by Starting Letter.PY` | UDF, list filtering, indexing, multiple return values | Splits a list of words into two lists depending on whether each word starts with a vowel or consonant. |
| `Split Vowels and Consonants from String.py` | UDF, string traversal, membership testing | Separates characters in a string into a vowel string and a string of remaining characters. |
| `Square and Cube Tuple.py` | UDF, exponentiation, tuple return | Calculates and returns a `(square, cube)` tuple for a given number. |

---

### 5. OOP Concepts

The `OOP Concepts/` directory contains 21 scripts organized into foundational class-and-object modeling and single/multi-level inheritance hierarchies:

#### Class & object
Each script defines a domain-specific class with an `__init__()` constructor, a formatted `details()` display method, 5 sample instances stored in a list, and a `for` loop to print every object's attributes:

| Script Name | OOP Concepts Demonstrated | Summary |
| :--- | :--- | :--- |
| `car_class.py` | Class `Car`, `__init__()`, `details()`, list of objects | Models 5 cars with name, brand, fuel type, mileage, and price attributes. |
| `cricket_player_class.py` | Class `CricketPlayer`, `__init__()`, `details()`, list of objects | Models 5 cricket players with name, country, age, total runs, and role. |
| `electronic_device_class.py` | Class `ElectronicDevice`, `__init__()`, `details()`, list of objects | Models 5 electronic devices with name, brand, model, price, and warranty. |
| `fashion_product_class.py` | Class `FashionProduct`, `__init__()`, `details()`, list of objects | Models 5 fashion items with product name, brand, size, color, and price. |
| `flight_class.py` | Class `Flight`, `__init__()`, `details()`, list of objects | Models 5 flights with flight number, airline, source, destination, and ticket price. |
| `football_player_class.py` | Class `FootballPlayer`, `__init__()`, `details()`, list of objects | Models 5 football players with name, age, country, position, and jersey number. |
| `game_class.py` | Class `Game`, `__init__()`, `details()`, list of objects | Models 5 video games with title, genre/type, developer, release year, and price. |
| `hospital_class.py` | Class `Hospital`, `__init__()`, `details()`, list of objects | Models 5 hospitals with name, location, total beds, contact number, and specialization. |
| `movie_class.py` | Class `Movie`, `__init__()`, `details()`, list of objects | Models 5 movies with title, director, release year, rating, and language. |
| `online_order_class.py` | Class `OnlineOrder`, `__init__()`, `details()`, list of objects | Models 5 online orders with order ID, customer name, date, total amount, and payment status. |
| `pharmacy_class.py` | Class `Pharmacy`, `__init__()`, `details()`, list of objects | Models 5 medicines with name, company, type, price, and expiry date. |
| `product_class.py` | Class `Product`, `__init__()`, `details()`, list of objects | Models 5 retail products with product ID, name, category, price, and quantity. |
| `restaurant_class.py` | Class `Restaurant`, `__init__()`, `details()`, list of objects | Models 5 restaurants with name, location, rating, food type, and contact number. |
| `series_class.py` | Class `WebSeries`, `__init__()`, `details()`, list of objects | Models 5 web series with title, streaming platform, season count, genre, and rating. |
| `train_class.py` | Class `Train`, `__init__()`, `details()`, list of objects | Models 5 trains with train number, name, source, destination, and ticket price. |
| `wedding_class.py` | Class `Wedding`, `__init__()`, `details()`, list of objects | Models 5 wedding records with bride, groom, date, location, and guest count. |

#### Inheritance
| Script Name | OOP Concepts Demonstrated | Summary |
| :--- | :--- | :--- |
| `bank_account.py` | Single Inheritance (`BankAccount` -> `SavingsAccount`), `super().__init__()`, state-mutating methods | Implements deposit, validated withdrawal, balance inquiry, and percentage interest calculation across two savings accounts. |
| `employee_salary.py` | Multi-Level Inheritance (`Employee` -> `Manager` -> `SeniorManager`), `super().__init__()`, method chaining | Chains `details()` -> `show_manager()` -> `calculate_total_sal()` to print employee details, department, and total salary (`basic_salary + bonus`). |
| `family_details.py` | Multi-Level Inheritance (`GrandFather` -> `Father` -> `Child`), `super().__init__()`, method chaining | Displays a three-generation family tree by calling `grandfather_info()` and `father_info()` inside `Child.family_tree()`. |
| `school_student.py` | Single Inheritance (`Person` -> `Student`), `super().__init__()`, method chaining | Reuses `Person.introduce()` inside `Student.student_info()` to display name, age, school, and grade. |
| `vehicle_system.py` | Multi-Level Inheritance (`Vehicle` -> `Car` -> `ElectricCar`), `super().__init__()` | Extends vehicle attributes across three levels (`brand`/`model` -> `fuel_type` -> `battery_capacity`) with dedicated info methods. |

---

### 6. Patterns

The `Patterns/` directory contains 4 nested-loop scripts that render numerical right-angled triangle patterns in the console:

| Script Name | Concepts Covered | Summary |
| :--- | :--- | :--- |
| `Pattern 1.py` | Nested `for` loops, reverse `range()`, variable `n` | Prints a 5-row right-angled number triangle from `5` down to `1 2 3 4 5` using `n = 5`. |
| `right angled triangle 2.py` | Nested `for` loops, reverse `range()` | Prints a 5-row right-angled number triangle (`5`, `4 5`, ..., `1 2 3 4 5`) using hardcoded bounds. |
| `right angled triangle 3.py` | Nested `for` loops, `range()` | Prints an inverted 5-row right-angled number triangle starting from `1 2 3 4 5` down to `5`. |
| `right angled triangle.py` | Nested `for` loops, negative-step `range()` | Prints a 5-row descending right-angled number triangle (`5`, `5 4`, ..., `5 4 3 2 1`). |

---

## Original Notes and Explanations

The following conceptual explanations and institutional declarations are preserved verbatim from the repository's original source code comments and program definitions:

### Explanation of Mutability

> If we try to set numbers[1] = 25
> Python will display an error saying that a tuple object does not allow item assignment.
> Tuples are not changeable.
> On the hand lists are mutable meaning they can be changed after they are created.
> This means that once a tuple is created
> its elements can't be changed, added or removed.

### Institutional Mission, Vision & Core Values

From `first.py`:

> red & white multimedia education

* **Mission :**
  > To become a globally leading institute in preparing every student for the industry.

* **Vision :**
  > We empower the student to achieve a global career, by providing skills according to their potential through modern education.

* **Core Values (ISIU):**
  * **Integrity:**
    > Adherence to strong ethical principles, honesty, and fairness in all actions and decisions, creating trust among students, staff, and partners.
  * **Student-Centered Focus:**
    > Putting students first. Every decision and action is taken to benefit the students, helping them learn and succeed.
  * **Innovation:**
    > Coming up with new ideas and better ways of doing things. It's about thinking creatively and making education more effective.

---

## Getting Started

### Prerequisites

* Python 3.8 or higher installed on your system (Python 3.10+ required for `match-case` scripts in `Extra Tasks/`).

### Running Any Program

1. Clone the repository:
   ```bash
   git clone https://github.com/priyanshu-1368/Python-Practice.git
   cd Python-Practice
   ```

2. Run a script from the command line:
   ```bash
   python "Basics/even_and_divisable_by_3.py"
   ```

3. To run scripts with spaces in folder or file names, wrap the path in quotes:
   ```bash
   python "Datatypes in Detail/Lab Work - 5.1/Palindrome Check.py"
   ```

4. Run an Object-Oriented Programming script from `OOP Concepts/`:
   ```bash
   python "OOP Concepts/Inheritance/bank_account.py"
   ```
