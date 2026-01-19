def main():
    try:
        num = int(input("Enter a number: ").strip())
    except ValueError:
        print("Invalid input. Please enter an integer.")
        return

    if num % 2 == 0:
        print(f"{num} is even")
    else:
        print(f"{num} is odd")


if __name__ == "__main__":
    main()
