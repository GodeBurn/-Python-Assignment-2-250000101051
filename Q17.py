# Q17: Check whether a number is even or odd using a bitwise operator.


def main():
    try:
        num = int(input("Enter an integer: "))
    except ValueError:
        print("Invalid input. Please enter a valid integer.")
        return

    if (num & 1) == 0:
        print(f"{num} is Even.")
    else:
        print(f"{num} is Odd.")


if __name__ == "__main__":
    main()

