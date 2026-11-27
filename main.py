import random
import string
from collections import Counter


# Game settings
MIN_NUMBER = 1
MAX_NUMBER = 100
MAX_ATTEMPTS = 5
STARTING_SCORE = 100
POINTS_LOST_PER_WRONG_GUESS = 10


def play_game(best_score):
    """Run the number guessing game and return the best score so far."""
    while True:
        secret_number = random.randint(MIN_NUMBER, MAX_NUMBER)
        attempts = 0
        wrong_guesses = 0
        guessed_correctly = False

        print("\n===== NUMBER GUESSING GAME =====")
        print(f"I have selected a number between {MIN_NUMBER} and {MAX_NUMBER}.")
        print(f"You have {MAX_ATTEMPTS} attempts to guess it.")

        while attempts < MAX_ATTEMPTS:
            guess_text = input("\nEnter your guess: ").strip()

            # Check that the input is a whole number.
            try:
                guess = int(guess_text)
            except ValueError:
                print("Please enter a valid whole number.")
                continue

            # The guess must be inside the given range.
            if guess < MIN_NUMBER or guess > MAX_NUMBER:
                print(f"Please enter a number between {MIN_NUMBER} and {MAX_NUMBER}.")
                continue

            attempts += 1

            if guess == secret_number:
                print("Correct! You guessed the number.")
                guessed_correctly = True
                break
            elif guess > secret_number:
                print("Too high! Try a smaller number.")
            else:
                print("Too low! Try a bigger number.")

            wrong_guesses += 1
            print(f"Attempts left: {MAX_ATTEMPTS - attempts}")

        if not guessed_correctly:
            print("\nYou have used all your attempts.")
            print(f"The correct number was {secret_number}.")

        score = max(0, STARTING_SCORE - (wrong_guesses * POINTS_LOST_PER_WRONG_GUESS))
        print(f"Attempts used: {attempts}")
        print(f"Your score: {score}")

        if score > best_score:
            best_score = score
            print("This is your new best score!")
        else:
            print(f"Best score so far: {best_score}")

        # Ask whether the player wants another round.
        while True:
            play_again = input("\nDo you want to play again? (y/n): ").strip().lower()
            if play_again in ("y", "yes"):
                break
            elif play_again in ("n", "no"):
                print("Returning to the main menu.")
                return best_score
            else:
                print("Please enter y or n.")


def count_words(file_name):
    """Read a text file and display its word frequency."""
    try:
        with open(file_name, "r", encoding="utf-8") as file:
            text = file.read().lower()
    except FileNotFoundError:
        print(f"File not found: {file_name}")
        print("Please check the file name and try again.")
        return
    except UnicodeDecodeError:
        print("The file could not be read as UTF-8 text.")
        return

    # Remove punctuation and count the remaining words.
    text = text.translate(str.maketrans("", "", string.punctuation))
    words = text.split()
    word_counts = Counter(words)

    print(f"\n===== WORD COUNT: {file_name} =====")

    if not words:
        print("This file does not contain any words.")
        print("Total words: 0")
        print("Unique words: 0")
        return

    print(f"Total words: {len(words)}")
    print(f"Unique words: {len(word_counts)}")
    print("\n10 most common words:")
    print("Word                         Count")
    print("-" * 34)

    for word, count in word_counts.most_common(10):
        print(f"{word:<25}{count:>8}")


def main():
    """Show the main menu and run the selected option."""
    best_score = 0

    while True:
        print("\n========== MAIN MENU ==========")
        print("1) Play the number guessing game")
        print("2) Count words in a text file")
        print("3) Quit")

        choice = input("Choose an option (1-3): ").strip()

        if choice == "1":
            best_score = play_game(best_score)
        elif choice == "2":
            file_name = input("Enter file name (press Enter for sample.txt): ").strip()
            if file_name == "":
                file_name = "sample.txt"
            count_words(file_name)
        elif choice == "3":
            print("Thank you for using this program. Goodbye!")
            if best_score > 0:
                print(f"Your best score in this session was: {best_score}")
            break
        else:
            print("Invalid option. Please choose 1, 2 or 3.")


if __name__ == "__main__":
    main()
