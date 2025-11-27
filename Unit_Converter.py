def convert_length():
    print("\n--- LENGTH CONVERTER ---")
    print("Available units: m, km, cm")

    value = float(input("Enter value: "))
    from_u = input("From unit: ").lower()
    to_u = input("To unit: ").lower()

    # convert everything to meter first
    to_meter = {
        "m": 1,
        "km": 1000,
        "cm": 0.01
    }

    if from_u not in to_meter or to_u not in to_meter:
        print("Invalid unit!")
        return

    meter_value = value * to_meter[from_u]
    result = meter_value / to_meter[to_u]

    print(f"{value} {from_u} = {result} {to_u}\n")


def convert_weight():
    print("\n--- WEIGHT CONVERTER ---")
    print("Available units: kg, g, mg")

    value = float(input("Enter value: "))
    from_u = input("From unit: ").lower()
    to_u = input("To unit: ").lower()

    # convert everything to kg first
    to_kg = {
        "kg": 1,
        "g": 0.001,
        "mg": 0.000001
    }

    if from_u not in to_kg or to_u not in to_kg:
        print("Invalid unit!")
        return

    kg_value = value * to_kg[from_u]
    result = kg_value / to_kg[to_u]

    print(f"{value} {from_u} = {result} {to_u}\n")


def convert_temperature():
    print("\n--- TEMPERATURE CONVERTER ---")
    print("Units: C, F, K")

    value = float(input("Enter value: "))
    from_u = input("From unit (C/F/K): ").lower()
    to_u = input("To unit   (C/F/K): ").lower()

    if from_u == "c":
        c = value
    elif from_u == "f":
        c = (value - 32) * 5/9
    elif from_u == "k":
        c = value - 273.15
    else:
        print("Invalid unit!")
        return

    if to_u == "c":
        result = c
    elif to_u == "f":
        result = (c * 9/5) + 32
    elif to_u == "k":
        result = c + 273.15
    else:
        print("Invalid unit!")
        return

    print(f"{value} {from_u} = {result} {to_u}\n")


def main():
    while True:
        print("=== UNIT CONVERTER ===")
        print("1. Length")
        print("2. Temperature")
        print("3. Weight")
        print("4. Exit")

        choice = input("Choose option: ")

        if choice == "1":
            convert_length()
        elif choice == "2":
            convert_temperature()
        elif choice == "3":
            convert_weight()
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid choice! Try again.\n")

main()

