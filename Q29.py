# Q29: Check whether a number is divisible by 5 and 11.


def main():
    try:
        num = int(input("Enter an integer: "))
    except ValueError:
        print("Invalid input. Please enter a valid integer.")
        return

    if num % 5 == 0 and num % 11 == 0:
        print(f"{num} is divisible by both 5 and 11.")
    else:
        print(f"{num} is not divisible by both 5 and 11.")


if __name__ == "__main__":
    main()

