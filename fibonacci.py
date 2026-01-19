import sys


def fibonacci(n):
    a, b = 0, 1
    for _ in range(n):
        yield a
        a, b = b, a + b


def main():
    try:
        n = int(input("Enter number of terms (n): ").strip())
        if n < 0:
            print("Please enter a non-negative integer.")
            return
    except (ValueError, EOFError):
        print("Invalid input. Please enter an integer.")
        return

    for term in fibonacci(n):
        print(term, end=" ")

    print()

if __name__ == "__main__":
    main()
