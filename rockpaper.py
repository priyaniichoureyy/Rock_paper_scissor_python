import random


def get_computer_choice():
    choices = ["rock", "paper", "scissors"]
    return random.choice(choices)


def get_user_choice():
    user_input = input("Enter your choice (rock, paper, scissors): ").lower()
    while user_input not in ["rock", "paper", "scissors"]:
        print("Invalid choice. Please try again.")
        user_input = input("Enter your choice (rock, paper, scissors): ").lower()
    return user_input


def determine_winner(user_choice, computer_choice):
    if user_choice == computer_choice:
        return "It's a tie!"
    elif (user_choice == "rock" and computer_choice == "scissors") or \
            (user_choice == "paper" and computer_choice == "rock") or \
            (user_choice == "scissors" and computer_choice == "paper"):
        return "You win!"
    else:
        return "Computer wins!"


def display_aesthetic_blob():
    print("\n")
    print("  ★ Aesthetic Blob ★  ")
    print("     \\   ^__^")
    print("      \\  (oo)\\_______")
    print("         (__)\\       )\\/\\")
    print("             ||----w |")
    print("             ||     ||")
    print("\n")


def play_game():
    print("Welcome to the Aesthetic Blob Rock, Paper, Scissors Game!")

    display_aesthetic_blob()

    user_choice = get_user_choice()
    computer_choice = get_computer_choice()

    print(f"\nYou chose: {user_choice}")
    print(f"Computer chose: {computer_choice}")

    result = determine_winner(user_choice, computer_choice)
    print(f"\n{result}")

    display_aesthetic_blob()


# Start the game
if __name__ == "__main__":
    play_game()
