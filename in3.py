import random

def get_user_choice():
    """Prompt until user types ‘rock’, ‘paper’ or ‘scissors’ (any case)."""
    valid = ("rock", "paper", "scissors")
    while True:
        choice = input("Your move (rock, paper, scissors): ").strip().lower()
        if choice in valid:
            return choice
        print("❗ Invalid entry — type rock, paper, or scissors.")

def get_computer_choice():
    """Randomly pick one of rock/paper/scissors."""
    return random.choice(["rock", "paper", "scissors"])

def decide_winner(user, comp):
    """
    Decide outcome using minimal hard-coded pairs:

    Returns: tuple(str result, str reason), where result in ('tie','win','lose')
    Rules: rock beats scissors, scissors beats paper, paper beats rock.
    """
    if user == comp:
        return "tie", "Both chose {}".format(user)
    # Only three winning pairs, so we can compress logic
    wins = {"rock": "scissors", "scissors": "paper", "paper": "rock"}
    if wins[user] == comp:
        return "win", f"{user.capitalize()} beats {comp}"
    return "lose", f"{comp.capitalize()} beats {user}"

def prompt_play_again():
    """Ask if the player wants another round."""
    while True:
        ans = input("Play again? (y/n): ").strip().lower()
        if ans in ("y", "yes"):
            return True
        if ans in ("n", "no"):
            return False
        print("Please enter 'y' or 'n'.")

def main():
    print("Welcome to Rock–Paper–Scissors! Let’s play 🔥\n")
    user_score = comp_score = tie_score = 0

    while True:
        user = get_user_choice()
        comp = get_computer_choice()
        print(f"\nYou chose:    {user}")
        print(f"Computer chose: {comp}")

        result, reason = decide_winner(user, comp)
        print("\n" + {
            "win":  "🎉 You win!    " + reason,
            "lose": "😞 You lose!   " + reason,
            "tie":  "🔁 It’s a tie. " + reason
        }[result] + "\n")

        if result == "win":
            user_score += 1
        elif result == "lose":
            comp_score += 1
        else:
            tie_score += 1

        print(f"Score: You {user_score}  |  Computer {comp_score}  |  Ties {tie_score}\n")

        if not prompt_play_again():
            print("\nThanks for playing! Final score:")
            print(f"  You · {user_score}")
            print(f"  Computer · {comp_score}")
            print(f"  Ties · {tie_score}")
            break
        print("-" * 40)

if __name__ == "__main__":
    main()
