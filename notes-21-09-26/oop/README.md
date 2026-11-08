# Electronic Device Shopping Cart System

An object-oriented Python application that simulates an electronic device store and shopping cart system. Customers can browse different types of devices (Smartphones, Laptops, and Tablets), manage their shopping carts, and complete a checkout process while automatically updating inventory stock.

---

## Features

- **Object-Oriented Programming (OOP):** Utilizes a base `Device` class with inheritance for specialized subclasses (`Smartphone`, `Laptop`, and `Tablet`).
- **Inventory & Stock Management:** Tracks stock levels, prevents purchases of out-of-stock items, and automatically reduces stock upon successful checkout.
- **Dynamic Pricing & Discounts:** Includes methods to apply percentage-based discounts and calculate cart totals.
- **Shopping Cart Management:** Add items, specify quantities, remove items, view cart contents, and calculate total prices dynamically.

---

## Classes & Methods Overview

### 1. `Device` (Base Class)
- **Attributes:** `name`, `price`, `stock`, `warranty_period`
- **Methods:**
  - `display_info()`: Prints basic device details.
  - `apply_discount(discount_percentage)`: Calculates the new price after a discount.
  - `is_available(amount)`: Checks if the required quantity is in stock.
  - `reduce_stock(amount)`: Decrements the stock count.

### 2. Derived Classes
- **`Smartphone`**: Inherits from `Device` with extra attributes (`screen_size`, `battery_life`) and methods like `make_call()` and `install_app()`.
- **`Laptop`**: Inherits from `Device` with extra attributes (`ram_size`, `processor_speed`) and methods like `run_program()` and `use_keyboard()`.
- **`Tablet`**: Inherits from `Device` with extra attributes (`screen_resolution`, `weight`) and methods like `browse_internet()` and `use_touchscreen()`.

### 3. `Cart`
- **Attributes:** `items` (list of tuples containing device objects and quantities), `total_price`
- **Methods:**
  - `add_device(device, amount)`: Adds items if in stock and updates total price.
  - `remove_device(device, amount)`: Removes items and updates total price.
  - `get_total_price()`: Returns the current total price.
  - `print_items()`: Displays all items currently in the cart.
  - `checkout()`: Validates availability, processes stock reduction, prints a receipt, and clears the cart.

---

## UML Class Diagram

```text
       +-----------------------------------+
       |              Device               |
       +-----------------------------------+
       | - name                            |
       | - price                           |
       | - stock                           |
       | - warranty_period                 |
       +-----------------------------------+
       | + display_info()                  |
       | + apply_discount()                |
       | + is_available()                  |
       | + reduce_stock()                  |
       +-----------------------------------+
                 ^         ^         ^
                 |         |         |
        +--------+         |         +--------+
        |                  |                  |
+------------------+ +------------------+ +------------------+
|    Smartphone    | |      Laptop      | |      Tablet      |
+------------------+ +------------------+ +------------------+
| - screen_size    | | - ram_size       | | - screen_res     |
| - battery_life   | | - processor_spd  | | - weight         |
+------------------+ +------------------+ +------------------+
| + make_call()    | | + run_program()  | | + browse_internet|
| + install_app()  | | + use_keyboard() | | + use_touchscreen|
+------------------+ +------------------+ +------------------+