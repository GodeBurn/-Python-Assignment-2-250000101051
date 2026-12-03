# Q09: Calculate the last digit of a given integer using arithmetic operators.


def main():
    try:
        num = int(input("Enter an integer: "))
    except ValueError:
        print("Invalid input. Please enter a valid integer.")
        return

    last_digit = abs(num) % 10

    print(f"Last digit of {num}: {last_digit}")


if __name__ == "__main__":
    main()

