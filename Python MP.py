import random
import time

stages = [
    """
     ------
     |    |
     |
     |
     |
     |
    --------
    """,
    """
     ------
     |    |
     |    O
     |
     |
     |
    --------
    """,
    """
     ------
     |    |
     |    O
     |    |
     |
     |
    --------
    """,
    """
     ------
     |    |
     |    O
     |   /|
     |
     |
    --------
    """,
    """
     ------
     |    |
     |    O
     |   /|\\
     |
     |
    --------
    """,
    """
     ------
     |    |
     |    O
     |   /|\\
     |   /
     |
    --------
    """,
    """
     ------
     |    |
     |    O
     |   /|\\
     |   / \\
     |
    --------
    """
]

words = {
    "python": "A language that programmers love",
    "engineer": "Someone who solves real-world problems",
    "keyboard": "You are using this right now",
    "monitor": "Where everything appears",
    "internet": "A global network connecting computers",
    "algorithm": "Step-by-step procedure to solve a problem",
    "database": "Organized collection of data",
    "software": "Programs that run on a computer",
    "hardware": "Physical parts of a computer",
    "compiler": "Converts code into machine language"
}

# Select random word
word, main_hint = random.choice(list(words.items()))

guessed = ["_"] * len(word)
guessed_letters = []
wrong = 0
max_wrong = len(stages) - 1

# 🎯 Intro
print("\n🙂 Hey there! Let’s play Hangman.")
time.sleep(1)
print("I’m thinking of a word...")
time.sleep(1)

# 💡 First hint (category)
print("💡 Hint:", main_hint)

# 🎮 Game loop
while wrong < max_wrong and "_" in guessed:
    print(stages[wrong])
    print("Word:", " ".join(guessed))
    print("Guessed letters:", ", ".join(guessed_letters) if guessed_letters else "None")

    guess = input("\nTake a guess: ").lower()

    # Validation
    if len(guess) != 1 or not guess.isalpha():
        print("😅 Please enter a single valid letter.")
        continue

    if guess in guessed_letters:
        print("😉 You already guessed that letter.")
        continue

    guessed_letters.append(guess)

    if guess in word:
        print("😊 Correct guess!")
        for i in range(len(word)):
            if word[i] == guess:
                guessed[i] = guess
    else:
        wrong += 1
        print("😬 Wrong guess!")

        # 🔥 Progressive hints
        if wrong == 1:
            print("💡 Hint: First letter is", word[0].upper())

        elif wrong == 2:
            vowels = "aeiou"
            present_vowels = [v for v in vowels if v in word]
            if present_vowels:
                print("💡 Hint: The word contains vowel(s):", ", ".join(present_vowels))
            else:
                print("💡 Hint: No vowels in this word!")

        elif wrong == 3:
            hidden_indices = [i for i in range(len(word)) if guessed[i] == "_"]
            if hidden_indices:
                i = random.choice(hidden_indices)
                guessed[i] = word[i]
                print("💡 Hint: Revealing a letter for you 🙂")

# 🎯 Result
print(stages[wrong])

if "_" not in guessed:
    print("\n🎉 You Win! The word was:", word)
    print("Well played 👏")
else:
    print("\n💀 Game Over! The word was:", word)
    print("Better luck next time 🙂")
    
choice = input("\nDo you want to play again? (y/n): ").lower()
if choice == 'y':
    # restart program (simple way)
    import os
    os.system('python ' + __file__)