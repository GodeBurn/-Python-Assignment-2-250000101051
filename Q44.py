# Q44: Print all pairs of numbers from 1 to 5 using nested loops.


def main():
    print("All pairs of numbers from 1 to 5:")
    for i in range(1, 6):
        for j in range(1, 6):
            print(f"({i}, {j})", end=" ")
        print()


if __name__ == "__main__":
    main()

