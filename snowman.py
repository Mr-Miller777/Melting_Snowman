import random
from dotenv import load_dotenv

load_dotenv()


# List of secret words
WORDS = ["python", "git", "github", "snowman", "meltdown"]
MISTAKES = 3


def get_random_word():
    """Selects a random word from the list."""
    return WORDS[random.randint(0, len(WORDS) - 1)]


def get_user_input():
    guess = ""
    while not guess:
        guess = input("Guess a letter: ").lower().strip()
    print("You guessed:", guess)
    return guess


def swap_underscore_with_char(secret_word_lst, guess, guessed_letters_lst):
    for i in range(len(secret_word_lst)):
        if guess == secret_word_lst[i]:
            guessed_letters_lst[i] = guess
            return guessed_letters_lst
    return None


def play_game():
    secret_word = get_random_word()
    print("Welcome to Snowman Meltdown!")
    print("Secret word selected: " + secret_word)  # for testing, later remove this line

    # TODO: Build your game loop here.
    secret_word_lst = list(secret_word)
    guessed_letters_lst = list("_" * len(secret_word))
    print(f"Word: {" ".join(guessed_letters_lst)}")
    mistakes_counter = MISTAKES

    while mistakes_counter > 0 and "_" in guessed_letters_lst:

        guess = get_user_input()

        if guess not in secret_word:
            mistakes_counter -= 1
            print(f"Word: {" ".join(guessed_letters_lst)}")
        else:
            guessed_letters_lst = swap_underscore_with_char(secret_word_lst, guess, guessed_letters_lst)
            print(f"Word: {" ".join(guessed_letters_lst)}")
    if mistakes_counter == 0:
        print(f"Game Over! The word was: {secret_word}!")
    else:
        print("Congratulations, you saved the snowman!")



if __name__ == "__main__":
    play_game()