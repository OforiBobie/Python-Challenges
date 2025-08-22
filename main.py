import random
def number_guessing_game():
    print("=====================================")
    print("      Welcome to Number Guessing      ")
    print("=====================================")
    print("Rules:")
    print("1. The computer will think of a number between 1 and 100.")
    print("2. You need to guess the number within the given attempts.")
    print("3. You will get hints after each wrong guess.")
    print("")
    # Difficulty selection
    print("Choose a difficulty level:")
    print("1. Easy   (10 attempts)")
    print("2. Medium (7 attempts)")
    print("3. Hard   (5 attempts)")

    choice = input("Enter your choice (1/2/3): ")

    if choice == "1":
        attempts = 10
    elif choice == "2":
        attempts = 7
    elif choice == "3":
        attempts = 5
    else:
        print("Invalid choice. Defaulting to Medium difficulty.")
        attempts = 7
    # Generate random number
    secret_number = random.randint(1, 100)
    print("\nI have chosen a number between 1 and 100.")
    print(f"You have {attempts} attempts to guess it correctly.")
    print("")
    while attempts > 0:
        try:
            guess = int(input("Enter your guess: "))
        except ValueError:
            print("Invalid input. Please enter a number.\n")
            continue
        if guess == secret_number:
            print(f"Congratulations! You guessed the number {secret_number} correctly.")
            break
        elif guess < secret_number:
            print("Too low. Try a higher number.")
        else:
            print("Too high. Try a lower number.")
        attempts -= 1
        print(f"Attempts left: {attempts}\n")
    if attempts == 0:
        print(f"Game Over! The correct number was {secret_number}.")
    # Ask for replay
    replay = input("\nDo you want to play again? (yes/no): ").lower()
    if replay == "yes":
        number_guessing_game()
    else:
        print("Thanks for playing! Goodbye.")
# Run the game
number_guessing_game()
