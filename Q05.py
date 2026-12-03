# Q05: Calculate the square and cube of a number using arithmetic operators.


def main():
    try:
        num = float(input("Enter a number: "))
    except ValueError:
        print("Invalid input. Please enter a valid number.")
        return

    square = num ** 2
    cube = num ** 3

    print(f"Square of {num}: {square}")
    print(f"Cube of {num}: {cube}")


if __name__ == "__main__":
    main()

