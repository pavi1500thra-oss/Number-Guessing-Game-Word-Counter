# PYTHON TOOLKIT


import random
import string
from collections import Counter


# NUMBER GUESSING GAME

best_score = 0
# FUNCTION TO PLAY THE NUMBER GUESSING GAME

def play_game():
    global best_score

    secret_number = random.randint(1, 100)
    attempts = 5
    score = 100
    wrong_guesses = 0

    print("\n" + "=" * 40)
    print("       NUMBER GUESSING GAME")
    print("=" * 40)

    print("\nI have selected a number between 1 and 100.")
    print("You have 5 attempts to guess it.")

    while attempts > 0:

        try:
            guess = int(input("\nEnter your guess: "))

        except ValueError:
            print("Invalid input! Please enter a number.")
            continue

        if guess < 1 or guess > 100:
            print("Please enter a number between 1 and 100.")
            continue

        if guess == secret_number:
            print("Correct! You guessed the number!")
            break

        elif guess > secret_number:
            print("Too High! Try again.")

        else:
            print("Too Low! Try again.")

        attempts -= 1
        score -= 10
        wrong_guesses += 1

        print("Attempts remaining:", attempts)

    if attempts == 0:
        print("\nGame Over! You ran out of attempts.")
        print("The secret number was:", secret_number)
        score = 0

    print("\n========== GAME RESULTS ==========")
    print("Total wrong guesses:", wrong_guesses)
    print("Final score:", score)

    if score > best_score:
        best_score = score

    print("Best score:", best_score)
    print("=================================")


# WORD COUNTER
#FUNCTION TO COUNT WORDS IN A FILE

def count_words(path):

    try:
        with open(path, "r", encoding="utf-8") as file:
            text = file.read()

    except FileNotFoundError:
        print("File not found:", path)
        return None

    text = text.lower()

    text = text.translate(
        str.maketrans("", "", string.punctuation)
    )

    words = text.split()

    word_counts = Counter(words)

    return word_counts


def word_counter():

    print("\n" + "=" * 40)
    print("           WORD COUNTER")
    print("=" * 40)

    counts = count_words("sample.txt")

    if counts is None:
        return

    print("\nTotal words:", sum(counts.values()))
    print("Unique words:", len(counts))

    print("\nMost Common Words:")
    print("-" * 30)
    print(f"{'Word':<20}{'Count':>10}")
    print("-" * 30)

    for word, number in counts.most_common(10):
        print(f"{word:<20}{number:>10}")

    print("-" * 30)


# MAIN MENU

while True:
    #INITIALIZE THE MAIN MENU

    print("\n" + "=" * 45)
    print("       NUMBER GUESSING GAME & WORD COUNTER")
    print("=" * 45)
    #INITIALIZE THE OPTIONS FOR THE USER TO CHOSSE FROM

    print("\n1. Number Guessing Game")
    print("2. Word Counter")
    print("3. Exit")

    print("-" * 45)
    #USER INPUT FOR CHOICE

    choice = input("Enter your choice (1-3): ")
    #CONDITIONAL STATEMENTS

    if choice == "1":
        play_game()

    elif choice == "2":
        word_counter()

    elif choice == "3":
        print("\nThank you for using the Python Toolkit!")
        print("Goodbye!")
        break
    #INVALID CHOICE HANDLING

    else:
        print("\nInvalid choice! Please enter 1, 2 or 3.")
