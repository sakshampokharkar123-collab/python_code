class Product:
    def __init__(self, name, product_id, price, quantity):
        self.name = name
        self.product_id = product_id
        self.price = price
        self.quantity = quantity

    def display(self):
        print("Product Name:", self.name)
        print("Product ID:", self.product_id)
        print("Price:", self.price)
        print("Quantity:", self.quantity)


class ProductMgmtSystem:
    def __init__(self):
        self.product_list = []

    # Insert Product
    def insert_product(self, name, product_id, price, quantity):
        product = Product(name, product_id, price, quantity)
        self.product_list.append(product)
        print("Product inserted successfully!")

    # Display Products
    def display_product(self):
        if len(self.product_list) == 0:
            print("No products found!")
        else:
            for product in self.product_list:
                product.display()
                print("---")

    # Delete Product
    def delete_product(self, product_id):
        for product in self.product_list:
            if product.product_id == product_id:
                self.product_list.remove(product)
                print("Product deleted successfully!")
                return

        print("Product not found!")

    # Sort Products
    def sort_products(self, sort_by="id", descending=False):
        if not self.product_list:
            print("No products to sort!")
            return

        key_map = {
            "name": lambda p: p.name.lower(),
            "id": lambda p: p.product_id,
            "price": lambda p: p.price,
            "quantity": lambda p: p.quantity,
        }

        if sort_by not in key_map:
            print("Invalid sort field!")
            return

        self.product_list.sort(key=key_map[sort_by], reverse=descending)
        order = "descending" if descending else "ascending"
        print(f"Products sorted by {sort_by} ({order})!")


def main():
    system = ProductMgmtSystem()

    while True:
        print("\n===== Product Management System =====")
        print("1. Insert Product")
        print("2. Display Products")
        print("3. Delete Product")
        print("4. Sort Products")
        print("5. Exit")

        choice = int(input("Enter your choice: "))

        if choice == 1:
            name = input("Enter Product Name: ")
            product_id = int(input("Enter Product ID: "))
            price = float(input("Enter Product Price: "))
            quantity = int(input("Enter Product Quantity: "))

            system.insert_product(name, product_id, price, quantity)

        elif choice == 2:
            system.display_product()

        elif choice == 3:
            product_id = int(input("Enter Product ID to delete: "))
            system.delete_product(product_id)

        elif choice == 4:
            print("Sort by: 1. Name  2. Product ID  3. Price  4. Quantity")
            field_choice = int(input("Choose field: "))
            field_map = {1: "name", 2: "id", 3: "price", 4: "quantity"}

            if field_choice not in field_map:
                print("Invalid field choice! Try again.")
                continue

            order_choice = input("Descending order? (y/n): ").strip().lower()
            descending = order_choice == "y"
            system.sort_products(sort_by=field_map[field_choice], descending=descending)

        elif choice == 5:
            print("Thank you! Exiting...")
            break

        else:
            print("Invalid choice! Try again.")


if __name__ == "__main__":
    main()