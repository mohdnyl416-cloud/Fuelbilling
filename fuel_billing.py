
def calculate_bill(fuel_type, quantity, price_per_litre):
    fuel_type = fuel_type.strip().capitalize()

    if fuel_type not in ["Petrol", "Diesel"]:
        raise ValueError("Fuel type must be Petrol or Diesel")

    if quantity <= 0 or price_per_litre <= 0:
        raise ValueError("Quantity and price must be positive")

    subtotal = quantity * price_per_litre

    # Apply 5% discount if purchase exceeds Rs. 2000
    if subtotal > 2000:
        discount = subtotal * 0.05
    else:
        discount = 0

    total = subtotal - discount

    return {
        "fuel_type": fuel_type,
        "quantity": quantity,
        "price_per_litre": price_per_litre,
        "subtotal": subtotal,
        "discount": discount,
        "total": total
    }


if __name__ == "__main__":
    print("================================")
    print("       PETROL PUMP BILL")
    print("================================")

    fuel = input("Enter fuel type (Petrol/Diesel): ")
    quantity = float(input("Enter quantity in litres: "))
    price = float(input("Enter price per litre: Rs. "))

    try:
        bill = calculate_bill(fuel, quantity, price)

        print("\n========== PURCHASE DETAILS ==========")
        print("Fuel Type       :", bill["fuel_type"])
        print("Quantity        :", bill["quantity"], "litres")
        print("Price per Litre : Rs.", bill["price_per_litre"])
        print("Subtotal        : Rs.", bill["subtotal"])
        print("Discount        : Rs.", bill["discount"])
        print("Total Cost      : Rs.", bill["total"])
        print("======================================")

    except ValueError as error:
        print("Error:", error)
