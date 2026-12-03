# Q13: Check whether a number lies between 10 and 100 using logical operators.


def main():
    try:
        num = float(input("Enter a number: "))
    except ValueError:
        print("Invalid input. Please enter a valid number.")
        return

    if num >= 10 and num <= 100:
        print(f"{num} lies between 10 and 100.")
    else:
        print(f"{num} does not lie between 10 and 100.")


if __name__ == "__main__":
    main()

