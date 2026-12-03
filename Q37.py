# Q37: Count the number of digits in a given integer.


def main():
    try:
        num = int(input("Enter an integer: "))
    except ValueError:
        print("Invalid input. Please enter a valid integer.")
        return

    temp = abs(num)
    if temp == 0:
        count = 1
    else:
        count = 0
        while temp > 0:
            temp //= 10
            count += 1

    print(f"Number of digits in {num}: {count}")


if __name__ == "__main__":
    main()

