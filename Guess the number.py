def main():
    print()
    print()
    range_num = int(input("Welcome to 'Guess the Number'! Please enter the maximum number for the range: "))
    # Fix: Use f-string for proper string formatting
    guess = int(input(f"pick a number from one to {range_num}!"))

    import random
    secret_num = random.randint(1, range_num)

    while guess != secret_num:
        print("wrong! try again")
        guess = int(input(f"pick another number from one to {range_num}!"))
    print("Congratulations! You guessed the number.")

if __name__ == "__main__":
    main()