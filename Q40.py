# Q40: Print all prime numbers within a given range.


def main():
    try:
        start = int(input("Enter start of range: "))
        end = int(input("Enter end of range: "))
    except ValueError:
        print("Invalid input. Please enter valid integers.")
        return

    if start > end:
        print("Invalid range. Start must be less than or equal to end.")
        return

    print(f"Prime numbers between {start} and {end}:")
    found = False
    for num in range(max(2, start), end + 1):
        is_prime = True
        for i in range(2, int(num ** 0.5) + 1):
            if num % i == 0:
                is_prime = False
                break
        if is_prime:
            print(num, end=" ")
            found = True

    if not found:
        print("None", end="")
    print()


if __name__ == "__main__":
    main()

