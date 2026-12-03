# Q32: Print all even numbers between 1 and 100.


def main():
    print("Even numbers between 1 and 100:")
    for num in range(2, 101, 2):
        print(num, end=" ")
    print()


if __name__ == "__main__":
    main()

