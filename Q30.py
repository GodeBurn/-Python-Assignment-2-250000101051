# Q30: Calculate electricity charges using different slabs with nested if statements.


def main():
    try:
        units = float(input("Enter electricity units consumed: "))
    except ValueError:
        print("Invalid input. Please enter a valid number of units.")
        return

    if units < 0:
        print("Invalid input. Units consumed cannot be negative.")
        return

    if units <= 100:
        bill = units * 1.50
    else:
        if units <= 200:
            bill = (100 * 1.50) + (units - 100) * 2.50
        else:
            bill = (100 * 1.50) + (100 * 2.50) + (units - 200) * 4.00

    print(f"Total electricity bill for {units} units: Rs. {bill:.2f}")


if __name__ == "__main__":
    main()

