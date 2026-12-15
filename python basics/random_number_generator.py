import random

play_again = "yes"

# Boucle principale englobant tout le programme
while play_again.lower() in ["yes", "y", "oui", "o"]:
    print("\nWelcome to the Guess the Number game!")
    print("Choose a difficulty level:")
    print("1. Easy (15 attempts)")
    print("2. Normal (10 attempts)")
    print("3. Hard (5 attempts)")
    
    # Choix de la difficulté
    difficulty = input("Enter 1, 2, or 3: ")
    
    if difficulty == "1":
        max_attempts = 15
    elif difficulty == "2":
        max_attempts = 10
    elif difficulty == "3":
        max_attempts = 5
    else:
        print("Invalid choice. Defaulting to Normal (10 attempts).")
        max_attempts = 10

    secret_number = random.randint(1, 100)
    attempts = 0
    guess = None

    print(f"\nI'm thinking of a number between 1 and 100. You have {max_attempts} attempts.")

    # Boucle de la partie en cours
    while guess != secret_number and attempts < max_attempts:
        guess = int(input("Enter your guess: "))
        attempts += 1
        remaining = max_attempts - attempts

        if guess > secret_number:
            print(f"Your guess is too high. Attempts left: {remaining}")
        elif guess < secret_number:
            print(f"Your guess is too low. Attempts left: {remaining}")
        else:
            print(f"Congratulations! You guessed the number correctly in {attempts} attempts!")

    # Vérification si le joueur a perdu par manque d'essais
    if guess != secret_number:
        print(f"\nGame Over! You've used all {max_attempts} attempts. The number was {secret_number}.")

    # Demander au joueur s'il veut recommencer
    play_again = input("\nDo you want to play again? (yes/no): ")

print("Thanks for playing! Goodbye.")
