import random

CHOICE_ALIASES = {
    'r': 'rock',
    'p': 'paper',
    's': 'scissors'
}

WIN_MAP = {
    'rock': 'scissors',
    'scissors': 'paper',
    'paper': 'rock'
}


def get_user_choice():
    prompt = "Choose [r]ock, [p]aper, or [s]cissors (or type the full word): "
    while True:
        raw = input(prompt).strip().lower()
        if not raw:
            print("Please enter a choice.")
            continue
        if raw in CHOICE_ALIASES:
            return CHOICE_ALIASES[raw]
        if raw in CHOICE_ALIASES.values():
            return raw
        print("Invalid input — enter r, p, s or rock/paper/scissors.")


def get_computer_choice():
    return random.choice(list(WIN_MAP.keys()))


def decide_winner(user, comp):
    if user == comp:
        return 'tie'
    if WIN_MAP[user] == comp:
        return 'user'
    return 'computer'


def main():
    print("Welcome to Rock, Paper, Scissors!")
    print("Instructions: Enter r/p/s or the full word. Press Ctrl+C to quit.")

    user_score = 0
    comp_score = 0
    round_no = 0

    try:
        while True:
            round_no += 1
            print(f"\n--- Round {round_no} ---")
            user = get_user_choice()
            comp = get_computer_choice()
            print(f"You chose: {user}")
            print(f"Computer chose: {comp}")

            result = decide_winner(user, comp)
            if result == 'tie':
                print("Result: It's a tie!")
            elif result == 'user':
                print("Result: You win this round!")
                user_score += 1
            else:
                print("Result: Computer wins this round.")
                comp_score += 1

            print(f"Score -> You: {user_score}  Computer: {comp_score}")

            again = input("Play again? (y/n): ").strip().lower()
            if again not in ('y', 'yes'):
                print("Thanks for playing — final score:")
                print(f"You: {user_score}  Computer: {comp_score}")
                break
    except KeyboardInterrupt:
        print("\nGame interrupted. Goodbye!")


if __name__ == '__main__':
    main()
