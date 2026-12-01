"""
ASSIGNMENT 12B: SPRINT 2 - FUNCTIONAL STUBS
Project: Bober Custard POS
"""

import random  # from magic_8ball.py
import employees
import read_menu

DATA_FILE = "final\\order.txt"


def get_menu_values():
    """Return the menu values as a fresh dictionary each time they are needed."""
    menu_items = read_menu.read_menu() or {}
    topping_text, size_text, price_text, mixed_text, flavor_text = (
        read_menu.split_into_variables(menu_items)
    )
    return {
        "toppings": topping_text or "",
        "sizes": size_text or "",
        "prices": price_text or "",
        "mixed": mixed_text or "",
        "flavors": flavor_text or "",
    }


def take_order():
    """collects the amount of scoops, amount of toppings, which types of topping, and how much mixed"""
    # TODO: Get size, toppings and how much mixed
    name = input("Can I get a name for the order: ")
    menu_values = get_menu_values()
    size_text = menu_values["sizes"]
    flavors_text = menu_values["flavors"]
    topping_text = menu_values["toppings"]
    price_text = menu_values["prices"]
    mixed_text = menu_values["mixed"]

    sizes = []
    for size in size_text.split(","):
        size = size.strip()
        if size != "":
            sizes.append(size)
    flavors = []
    for flavor in flavors_text.split(","):
        flavor = flavor.strip()
        if flavor != "":
            flavors.append(flavor)

    toppings = []
    for topping in topping_text.split(","):
        topping = topping.strip()
        if topping != "" and topping.lower() != "plain":
            toppings.append(topping)
    mixed = []
    for mix in mixed_text.split(","):
        mix = mix.strip()
        if mix != "":
            mixed.append(mix)

    while True:
        read_menu.print_flavors(", ".join(flavors))
        try:
            flavor_choice = int(input("Please enter the number for your flavor: "))
            if 1 <= flavor_choice <= len(flavors):
                chosen_flavor = flavors[flavor_choice - 1]
                break
            print(f"Please choose a number from 1 to {len(flavors)}.")
        except ValueError:
            print("Please enter a number.")

    while True:
        read_menu.print_mixed(", ".join(mixed))
        try:
            mixed_choice = int(input("Please enter the number for the mix level: "))
            if 1 <= mixed_choice <= len(mixed):
                chosen_mixed = mixed[mixed_choice - 1]
                break
            print(f"Please choose a number from 1 to {len(mixed)}.")
        except ValueError:
            print("Please enter a number.")

    read_menu.print_sizes(size_text, price_text)
    list_length = len(sizes)

    while True:
        try:
            size_choice = int(input("\nPlease enter the number for your size: "))
            if 1 <= size_choice <= list_length:
                break
            print(f"Please choose a number from 1 to {list_length}.")
        except ValueError:
            print("Please enter a number.")

    chosen_toppings = []
    while True:
        read_menu.print_toppings(",".join(toppings))
        toppings_length = len(toppings)
        try:
            topping_choice = int(
                input("Choose a topping number (0 for plain/finish): ")
            )
            if topping_choice == 0:
                break
            if 1 <= topping_choice <= toppings_length:
                chosen_toppings.append(toppings[topping_choice - 1])
            else:
                print(f"Please choose a number from 0 to {toppings_length}.")
        except ValueError:
            print("Please enter a number.")

    return name, size_choice, chosen_flavor, chosen_mixed, chosen_toppings


def calculate_total(size_choice, chosen_toppings):
    """Return the size price plus $1 for each topping after the second."""
    total = get_price(size_choice)
    extra_toppings = len(chosen_toppings) - 2
    if extra_toppings > 0:
        total = total + extra_toppings
    return total


def get_price(size_choice):
    menu_values = get_menu_values()
    price_text = menu_values["prices"]
    prices = []
    for price in price_text.split(","):
        price = price.strip()
        if price != "":
            prices.append(price)
    return float(prices[size_choice - 1])


def customer_info(name):
    """Create a short system label and a readable customer label."""
    order_number = random.randint(1, 99)
    system_label = f"{order_number:02d}, {name}"
    customer_label = f"Customer {name}, number {order_number}"
    return system_label, customer_label


def send_data(
    system_label,
    size_choice,
    chosen_flavor,
    chosen_mixed,
    chosen_toppings,
    subtotal,
    discount_rate,
    employee_number,
    discount_amount,
    total,
):
    """Print an organized ticket for the person making the custard."""
    size_text = get_menu_values()["sizes"]
    sizes = size_text.split(",")
    print("\n--- Custard Order ---")
    print(f"Order: {system_label}")
    print(f"Flavor: {chosen_flavor}")
    print(f"Mix level: {chosen_mixed}")
    print(f"Base: {sizes[size_choice - 1].strip()}")
    if employee_number != "":
        print(f"Employee number: {employee_number}")
    print("Toppings:")
    if chosen_toppings:
        for topping in chosen_toppings:
            print(f"- {topping}")
    else:
        print("- Plain")
    print(f"Subtotal: ${subtotal:.2f}")
    print(f"Employee discount: {discount_rate:.0%} (-${discount_amount:.2f})")
    print(f"Total: ${total:.2f}")
    output_file = DATA_FILE
    if discount_rate > 0:
        output_file = employees.EMPLOYEE_ORDERS_FILE
    with open(output_file, "a") as file:
        file.write(f"Order: {system_label}\n")
        file.write(f"Flavor: {chosen_flavor}\n")
        file.write(f"Mix level: {chosen_mixed}\n")
        file.write(f"Base: {sizes[size_choice - 1].strip()}\n")
        if employee_number != "":
            file.write(f"Employee number: {employee_number}\n")
        file.write("Toppings:\n")
        if chosen_toppings:
            for topping in chosen_toppings:
                file.write(f"- {topping}\n")
        else:
            file.write("- Plain\n")
        file.write(f"Subtotal: ${subtotal:.2f}\n")
        file.write(f"Employee discount: {discount_rate:.0%} (-${discount_amount:.2f})\n")
        file.write(f"Total: ${total:.2f}\n")
        file.write("\n")


def main():
    name, size_choice, chosen_flavor, chosen_mixed, chosen_toppings = take_order()
    system_label, customer_label = customer_info(name)
    subtotal = calculate_total(size_choice, chosen_toppings)
    discount_rate, employee_number = employees.get_employee_discount()
    discount_amount = subtotal * discount_rate
    total = subtotal - discount_amount

    print(f"\n{customer_label}")
    send_data(
        system_label,
        size_choice,
        chosen_flavor,
        chosen_mixed,
        chosen_toppings,
        subtotal,
        discount_rate,
        employee_number,
        discount_amount,
        total,
    )


if __name__ == "__main__":
    main()
