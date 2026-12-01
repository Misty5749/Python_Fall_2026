# Bober Custard POS

A beginner-friendly Python console program for taking custard orders.

## Requirements

- Python 3
- No additional packages

## Run the program

From the repository's main folder, run:

```text
python final\final.py
```

In VS Code, you can also open `final.py` and run it with the workspace's Python interpreter. Keep the repository's main folder as the working folder so the program can find `final\menu.txt` and save orders in `final\order.txt`.

## How it works

The program asks for a customer's name, flavor, mix level, size, and toppings. It asks for an employee number; press Enter to skip the employee discount. A registered employee must enter their number to receive 50% off. Regular orders are saved in `order.txt`; discounted employee orders are saved in `employee_orders.txt`.

## Project files

- `final.py` runs the ordering program.
- `read_menu.py` reads and displays menu information.
- `employees.py` registers employees and checks employee numbers for discounts.
- `employees.txt` stores employee numbers, one per line.
- `employee_orders.txt` stores discounted employee orders.
- `menu.txt` contains the sizes, prices, toppings, flavors, and mixed options.
- `order.txt` stores saved order tickets.

To register an employee, run `python final\employees.py` from the repository's main folder. The program displays a new number that starts with `190` followed by four digits. Give that number to the employee; they must enter it to receive the discount.

