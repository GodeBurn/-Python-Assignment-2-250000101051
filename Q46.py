# Q46: Print numbers from 1 to 20 while skipping multiples of 3 using continue.


def main():
    print("Numbers from 1 to 20 (excluding multiples of 3):")
    for num in range(1, 21):
        if num % 3 == 0:
            continue
        print(num, end=" ")
    print()


if __name__ == "__main__":
    main()

