"""Simple Unit Converter"""


def convert_length(value, unit):
    if unit == "km":
        return value * 0.621371  # km -> miles
    if unit == "mi":
        return value / 0.621371  # miles -> km
    raise ValueError("unit must be 'km' or 'mi'")


def convert_weight(value, unit):
    if unit == "kg":
        return value * 2.20462  # kg -> lb
    if unit == "lb":
        return value / 2.20462  # lb -> kg
    raise ValueError("unit must be 'kg' or 'lb'")


def convert_temperature(value, unit):
    if unit == "C":
        return value * 9 / 5 + 32  # C -> F
    if unit == "F":
        return (value - 32) * 5 / 9  # F -> C
    if unit == "K":
        return value - 273.15  # K -> C
    raise ValueError("unit must be 'C', 'F' or 'K'")


def main():
    print("===== Unit Converter =====")
    while True:
        print("\n1. Length  2. Weight  3. Temperature  4. Exit")
        choice = input("Choose an option: ")
        if choice == "4":
            print("Goodbye!")
            break
        if choice not in ("1", "2", "3"):
            print("Invalid choice!")
            continue
        try:
            value = float(input("Enter value: "))
            unit = input("Enter unit (km/mi, kg/lb, C/F/K): ")
            if choice == "1":
                print("Result:", convert_length(value, unit))
            elif choice == "2":
                print("Result:", convert_weight(value, unit))
            else:
                print("Result:", convert_temperature(value, unit))
        except ValueError as e:
            print("Error:", e)


if __name__ == "__main__":
    main()
