import random

words = ["python", "intern", "tiger", "school", "coding"]

word = random.choice(words)
guessed_word = ["_"] * len(word)

attempts = 6
guessed_letters = []

hangman = [
    """
       -----
       |   |
           |
           |
           |
           |
    =========
    """,
    """
       -----
       |   |
       O   |
           |
           |
           |
    =========
    """,
    """
       -----
       |   |
       O   |
       |   |
           |
           |
    =========
    """,
    """
       -----
       |   |
       O   |
      /|   |
           |
           |
    =========
    """,
    """
       -----
       |   |
       O   |
      /|\\  |
           |
           |
    =========
    """,
    """
       -----
       |   |
       O   |
      /|\\  |
      /    |
           |
    =========
    """,
    """
       -----
       |   |
       O   |
      /|\\  |
      / \\  |
           |
    =========
    """
]

print("----- Welcome to Hangman Game -----")
print("Guess the word one letter at a time!")
print("You have 6 incorrect attempts.")

while attempts > 0 and "_" in guessed_word:

    print(hangman[6 - attempts])
    print("\nWord:", " ".join(guessed_word))
    print("Remaining attempts:", attempts)

    guess = input("Enter a letter: ").lower()

    if len(guess) != 1 or not guess.isalpha():
        print("Please enter a single alphabet!")
        continue

    if guess in guessed_letters:
        print("You already guessed that letter!")
        continue

    guessed_letters.append(guess)

    if guess in word:
        print("Correct guess!")

        for i in range(len(word)):
            if word[i] == guess:
                guessed_word[i] = guess

    else:
        print("Wrong guess!")
        attempts -= 1

if "_" not in guessed_word:
    print("\nCongratulations! You guessed the word:", word)
    print("You won!")
else:
    print(hangman[6])
    print("\nGame Over!")
    print("The correct word was:", word)

