# Guess the Number Game
import random

def guess_number_game():
    print(" Guess the Number Game")
    print("-------------------------")

    while True:
        secret = random.randint(1, 100)
        attempts = 0
        print("\nI'm thinking of a number between 1 and 100!")

        while True:
            guess = input("Enter your guess: ")
            if not guess.isdigit():
                print(" Please enter a valid number!")
                continue

            guess = int(guess)
            if guess < 1 or guess > 100:
                print(" Guess must be between 1 and 100.")
                continue

            attempts += 1

            if guess < secret:
                print(" Too low! Try again.")
            elif guess > secret:
                print(" Too high! Try again.")
            else:
                print(f" Correct! The number was {secret}. You took {attempts} attempts.")
                break

        again = input("Play again? (y/n): ").lower()
        if again != 'y':
            print(" Thanks for playing Guess the Number!")
            break




#Rock, Paper, Scissors Game
import random

def rock_paper_scissors():
    print(" Rock, Paper, Scissors Game")
    print("---------------------------------")

    choices = ["rock", "paper", "scissors"]
    wins = 0
    losses = 0
    draws = 0

    while True:
        print("\nChoose: rock, paper, or scissors (or 'exit' to quit)")
        player = input("Your choice: ").lower()

        if player == "exit":
            print(f"\nFinal Score — Wins: {wins}, Losses: {losses}, Draws: {draws}")
            print(" Thanks for playing!")
            break

        if player not in choices:
            print(" Invalid input! Please enter rock, paper, or scissors.")
            continue

        computer = random.choice(choices)
        print(f" Computer chose: {computer}")

        if player == computer:
            print(" It's a draw!")
            draws += 1
        elif (player == "rock" and computer == "scissors") or \
             (player == "paper" and computer == "rock") or \
             (player == "scissors" and computer == "paper"):
            print(" You win this round!")
            wins += 1
        else:
            print(" You lose this round!")
            losses += 1

        print(f"Score — Wins: {wins}, Losses: {losses}, Draws: {draws}")


#main menu

def main():
    while True:
        print("\n===================================")
        print("  PART B: PYTHON GAMES MENU  ")
        print("===================================")
        print("1. Guess the Number Game")
        print("2. Rock Paper Scissors Game")
        print("3. Exit")
        print("===================================")

        choice = input("Enter your choice (1–3): ")

        if choice == "1":
            guess_number_game()
        elif choice == "2":
            rock_paper_scissors()
        elif choice == "3":
            print(" Thanks for playing! Goodbye.")
            break
        else:
            print(" Invalid choice! Please select 1, 2, or 3.")

# Run the menu
if __name__ == "__main__":
    main()



