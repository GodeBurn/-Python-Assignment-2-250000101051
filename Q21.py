# Q21: Check whether a number is positive, negative or zero.


def main():
    try:
        num = float(input("Enter a number: "))
    except ValueError:
        print("Invalid input. Please enter a valid number.")
        return

    if num > 0:
        print(f"{num} is Positive.")
    elif num < 0:
        print(f"{num} is Negative.")
    else:
        print("The number is Zero.")


if __name__ == "__main__":
    main()

