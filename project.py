# ------------------online shopping cart

class Product:
    def __init__(self, pid, name, price):
        self.pid = pid
        self.name = name
        self.price = price
    def __str__(self):
        return f"{self.pid} - {self.name} : ₹{self.price}"
class Cart:
    def __init__(self):
        self.items = []
    def add_product(self, product):
        self.items.append(product)
        print(f"{product.name} added to cart!")
    def remove_product(self, pid):
        for item in self.items:
            if item.pid == pid:
                self.items.remove(item)
                print(f"{item.name} removed from cart!")
                return
        print("Product not found in cart!")
    def view_cart(self):
        if not self.items:
            print("Your cart is empty!")
            return
        print("\n--- YOUR CART ---")
        total = 0
        for item in self.items:
            print(f"{item.pid} - {item.name} : ₹{item.price}")
            total += item.price
        print(f"Total Amount: ₹{total}")
    def checkout(self):
        if not self.items:
            print("Cart is empty! Cannot checkout.")
            return
        total = sum(item.price for item in self.items)
        print("\n--- BILL DETAILS ---")
        for item in self.items:
            print(f"{item.name} : ₹{item.price}")
        print(f"Total Payable Amount: ₹{total}")
        print("Thank you for shopping!")
        self.items.clear()
class Shop:
    def __init__(self):
        self.products = [
            Product(1, "Laptop", 55000),
            Product(2, "Smartphone", 18000),
            Product(3, "Headphones", 1500),
            Product(4, "Keyboard", 700),
            Product(5, "Smartwatch", 2500),
            Product(6, "USB Cable", 150)
        ]
        self.cart = Cart()
    def view_products(self):
        print("\n--- AVAILABLE PRODUCTS ---")
        for p in self.products:
            print(p)
    def buy_product(self):
        self.view_products()
        pid = int(input("Enter product ID to add to cart: "))
        for p in self.products:
            if p.pid == pid:
                self.cart.add_product(p)
                return
        print("Invalid Product ID!")
    def remove_from_cart(self):
        if not self.cart.items:
            print("Cart is empty!")
            return

        self.cart.view_cart()
        pid = int(input("Enter product ID to remove: "))
        self.cart.remove_product(pid)
def main():
    shop = Shop()
    while True:
        print("\n===== ONLINE SHOPPING CART =====")
        print("1. View Products")
        print("2. Add Product to Cart")
        print("3. Remove Product from Cart")
        print("4. View Cart")
        print("5. Checkout")
        print("6. Exit")
        choice = input("Enter your choice: ")
        if choice == "1":
            shop.view_products()
        elif choice == "2":
            shop.buy_product()
        elif choice == "3":
            shop.remove_from_cart()
        elif choice == "4":
            shop.cart.view_cart()
        elif choice == "5":
            shop.cart.checkout()
        elif choice == "6":
            print("Exiting... Thank you for visiting!")
            break
        else:
            print("Invalid choice! Try again.")
if __name__ == "__main__":
    main()
