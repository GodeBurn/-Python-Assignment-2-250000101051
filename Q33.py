# Q33: Calculate the sum of the first N natural numbers.


def main():
    try:
        n = int(input("Enter a positive integer N: "))
    except ValueError:
        print("Invalid input. Please enter a valid integer.")
        return

    if n < 1:
        print("Invalid input. N must be at least 1.")
        return

    total = 0
    for i in range(1, n + 1):
        total += i

    print(f"Sum of first {n} natural numbers: {total}")


if __name__ == "__main__":
    main()

