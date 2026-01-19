def main():
    word = input("Enter a word: ").strip().lower()
    
    if not word:
        print("Please enter a valid word.")
        return

    if word == word[::-1]:
        print(f"'{word}' is a palindrome")
    else:
        print(f"'{word}' is not a palindrome")


if __name__ == "__main__":
    main()
