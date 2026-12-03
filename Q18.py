# Q18: Demonstrate membership operators in and not in.


def main():
    fruits = ["apple", "banana", "cherry", "mango"]
    print(f"Available fruits: {fruits}")

    item = input("Enter a fruit name to search: ").strip().lower()
    if not item:
        print("Invalid input. Fruit name cannot be empty.")
        return

    print(f"'{item}' in fruits: {item in fruits}")
    print(f"'{item}' not in fruits: {item not in fruits}")


if __name__ == "__main__":
    main()

