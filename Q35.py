# Q35: Print the multiplication table of a given number.


def main():
    try:
        num = int(input("Enter an integer: "))
    except ValueError:
        print("Invalid input. Please enter a valid integer.")
        return

    print(f"Multiplication Table of {num}:")
    for i in range(1, 11):
        print(f"{num} x {i:2} = {num * i}")


if __name__ == "__main__":
    main()

