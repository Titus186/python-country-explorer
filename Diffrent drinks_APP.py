class Drink:
    def __init__(self, name, price, stock):
        self.name = name
        self.price = price
        self.stock = stock


class DrinkApp:
    def __init__(self):
        self.drinks = []
        self.cart = []

    def add_drink(self, name, price, stock):
        self.drinks.append(Drink(name, price, stock))
        print(f"Added {name} to drinks list.")

    def view_drinks(self):
        if not self.drinks:
            print("No drinks yet.")
            return
        for d in self.drinks:
            print(f"{d.name} - ${d.price} (stock: {d.stock})")

    def order_drink(self, name, qty):
        for d in self.drinks:
            if d.name == name:
                if d.stock >= qty:
                    d.stock -= qty
                    self.cart.append((d.name, d.price, qty))
                    print(f"Added {qty} {name}(s) to cart.")
                    return
                else:
                    print("Not enough stock.")
                    return
        print("Drink not found.")

    def update_drink(self, name, price=None, stock=None):
        for d in self.drinks:
            if d.name == name:
                if price is not None:
                    d.price = price
                if stock is not None:
                    d.stock = stock
                print(f"{name} updated.")
                return
        print("Drink not found.")

    def bill(self):
        if not self.cart:
            print("Cart is empty.")
            return
        total = sum(p * q for _, p, q in self.cart)
        print("\n--- Bill ---")
        for n, p, q in self.cart:
            print(f"{n} x{q} = ${p * q}")
        print(f"Total: ${total}")
        self.cart.clear()


# === MAIN MENU ===
app = DrinkApp()

while True:
    print("\n1. Add Drink\n2. View Drinks\n3. Order Drink\n4. Update Drink\n5. Bill\n6. Exit")
    ch = input("Choose: ")

    if ch == "1":
        n = input("Name: ")
        p = float(input("Price: "))
        s = int(input("Stock: "))
        app.add_drink(n, p, s)

    elif ch == "2":
        app.view_drinks()

    elif ch == "3":
        n = input("Drink name: ")
        q = int(input("Quantity: "))
        app.order_drink(n, q)

    elif ch == "4":
        n = input("Name: ")
        p = input("New price (blank to skip): ")
        p = float(p) if p else None
        s = input("New stock (blank to skip): ")
        s = int(s) if s else None
        app.update_drink(n, p, s)

    elif ch == "5":
        app.bill()

    elif ch == "6":
        break

    else:
        print("Invalid choice.")





                                    






                                












