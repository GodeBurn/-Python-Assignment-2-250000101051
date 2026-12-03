# Q14: Check whether a number is divisible by both 3 and 5 using logical operators.


def main():
    try:
        num = int(input("Enter an integer: "))
    except ValueError:
        print("Invalid input. Please enter a valid integer.")
        return

    if num % 3 == 0 and num % 5 == 0:
        print(f"{num} is divisible by both 3 and 5.")
    else:
        print(f"{num} is not divisible by both 3 and 5.")


if __name__ == "__main__":
    main()

