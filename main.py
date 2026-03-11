from order import Order
from storage import save_order, load_orders

PRODUCTS = {
    "1": ("Keyboard", 100),
    "2": ("Mus", 75),
    "3": ("Skärm", 600),
    "4": ("Hårddisk", 499),
}

def run_program():
    print("Välkommen till Datorprylar!")

    print("Produkter:")
    for key, value in PRODUCTS.items():
        print(f"{key}. {value[0]} - {value[1]} kr")

    while True:
        choice = input("Välj produkt: ")
        if choice in PRODUCTS:
            break
        print("Fel val, försök igen.")

    while True:
        try:
            quantity = int(input("Ange antal: "))
            if quantity > 0:
                break
            else:
                print("Antalet måste vara större än 0.")
        except ValueError:
            print("Skriv ett heltal.")

    product_name, price = PRODUCTS[choice]
    order = Order(product_name, price, quantity)

    total = order.calculate_total()

    print("\n--- Sammanfattning ---")
    print(f"Produkt: {product_name}")
    print(f"Antal: {quantity}")
    print(f"Totalt pris: {total} kr")

    save_order(order.to_dict())

    print("\nTidigare ordrar:")
    for o in load_orders():
        print(o)

while True:
    run_program()
    again = input("\nVill du köra igen? (ja/nej): ")
    if again.lower() != "ja":
        break
    