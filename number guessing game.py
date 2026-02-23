import random

def start_game():
    # 1. Setup the game variables
    secret_number = random.randint(1, 100)
    attempts_allowed = 7
    attempts_taken = 0
    
    print("--- Welcome to the Guessing Game! ---")
    print("I'm thinking of a number between 1 and 100.")
    print(f"You have {attempts_allowed} attempts to guess it.")

    # 2. Start the game loop
    while attempts_taken < attempts_allowed:
        # Get user input
        try:
            guess = int(input(f"\nAttempt {attempts_taken + 1}: Enter your guess: "))
        except ValueError:
            print("Please enter a valid whole number!")
            continue
        
        attempts_taken += 1

        # 3. Check the guess (String & Logic Manipulation)
        if guess < secret_number:
            print("Too low! Try a higher number.")
        elif guess > secret_number:
            print("Too high! Try a lower number.")
        else:
            print(f"Congratulations! You found it in {attempts_taken} tries!")
            return # Exit the function because they won

    # 4. End of game if they run out of attempts
    print(f"\nGame Over! You've used all {attempts_allowed} attempts.")
    print(f"The secret number was {secret_number}.")

# Run the game
start_game()