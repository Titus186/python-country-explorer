import os

# A single class for all menu items (coffee, bread, dessert, etc.)
class MenuItem:
    def __init__(self, name, price, category="General"):
        self.name = name
        self.price = price
        self.category = category



class Order:
    def __init__(self):
        self.items = []
        self.straws = {}  # track straw preference per drink

    def add_item(self, item):
        self.items.append(item)
        print(f"Added {item.name} to your order.")

        # Ask about straw if it's a drink
        if item.category == "Drink":
            choice = input("Would you like a straw? (yes/no): ").strip().lower()
            self.straws[item.name] = (choice == "yes")

    def total(self):
        return sum(item.price for item in self.items)

    def show_order(self):
        if not self.items:
            print("No items in order.")
            return
        print("\nYour order:")
        for i, item in enumerate(self.items, 1):
            straw_note = ""
            if item.category == "Drink":
                straw_note = " (with straw)" if self.straws.get(item.name) else " (no straw)"
            print(f"{i}. {item.name} - ${item.price:.2f}{straw_note}")
        print(f"Total: ${self.total():.2f}\n")

    def checkout(self):
        if not self.items:
            print("Your cart is empty.")
            return
        self.show_order()
        confirm = input("Proceed to checkout? (yes/no): ").strip().lower()
        if confirm == "yes":
            print("✅ Order confirmed! Thank you for visiting Titus's Bakery Spot!")
            self.items.clear()
            self.straws.clear()
        else:
            print("Checkout cancelled.")


def clear_screen():
    os.system("clear")  


def print_branding():
    print("\n" + "=" * 45)
    print(" ☕ Welcome to The best bakery Bakery Spot")
    print(" Location: Kansas City, Missouri ")
    print("=" * 45 + "\n")


def main():
    # Menu with categories
    menu = [
        # Drinks
        MenuItem("Espresso", 2.5, "Drink"),
        MenuItem("Latte", 3.5, "Drink"),
        MenuItem("Cappuccino", 3.0, "Drink"),
        MenuItem("Americano", 2.0, "Drink"),

        # Breads
        MenuItem("Sourdough Bread", 1.5, "Bread"),
        MenuItem("Whole Wheat Bread", 1.75, "Bread"),
        MenuItem("Honey Wheat Bread", 2.0, "Bread"),

        # Bakery
        MenuItem("Muffin", 2.45, "Bakery"),
        MenuItem("Cream Cheese Danish", 3.0, "Bakery"),

        # Desserts
        MenuItem("Brownie", 2.0, "Dessert"),
        MenuItem("Chocolate Chip Cookie", 2.0, "Dessert")
    ]

    categories = ["Drink", "Bread", "Bakery", "Dessert"]

    order = Order()

    while True:
        clear_screen()
        print_branding()

        print("--- Menu ---")
        index = 1
        for category in categories:
            print(f"\n {category}s:")
            for item in [m for m in menu if m.category == category]:
                print(f"  {index}. {item.name} - ${item.price:.2f}")
                index += 1

        print(f"\n {index}. View order")
        print(f" {index+1}. Checkout")
        print(f" {index+2}. Exit")

        choice = input("\nChoose an option: ")

        if choice.isdigit():
            choice = int(choice)
            if 1 <= choice <= len(menu):  # add menu item
                order.add_item(menu[choice - 1])
                input("\nPress Enter to continue...")
            elif choice == len(menu) + 1:  # view order
                clear_screen()
                print_branding()
                order.show_order()
                input("\nPress Enter to continue...")
            elif choice == len(menu) + 2:  # checkout
                clear_screen()
                print_branding()
                order.checkout()
                input("\nPress Enter to continue...")
            elif choice == len(menu) + 3:  # exit
                print_branding()
                print("Thank you for visiting Titus's Bakery")
                break
            else:
                print("Invalid choice. Try again.")
                input("\nPress Enter to continue...")
        else:
            print("Invalid input. Please enter a number.")
            input("\nPress Enter to continue...")


if __name__ == "__main__":
    main()
   
