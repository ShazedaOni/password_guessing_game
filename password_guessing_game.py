import random

easy_words = ["apple", "train", "tiger", "money", "love"]
medium_words = ["python", "Machine", "deep","planet", "laptop"]
hard_words = ["nomore", "diamond", "umbrella", "computer", " mountain"]

print("welome to the password guessing game.")
print("Choose a different level: easy, medium, or hard")

level = input('enter difficulty: ').lower()
if level == "easy":
    secret = random.choice(easy_words)
elif level == "medium":
    secret = random.choice(medium_words)
elif level == "hard":
    secret = random.choice(hard_words)
else:
    print("Invalid choice. Defaulting tp easy level")
    secret = random.choice(easy_words)

print("DEBUG: secret word is", secret)

attempts = 0
print("\nGuess the secret password")


while True:
    guess = input("Enter your guess: ").lower()
    attempts += 1

    if guess.lower() == secret.lower():
        print(f'Congratulations! You guessed it in {attempts} attempts.')
        break
    hint = ""
    for i in range(len(secret)):
        if i < len(guess) and guess[i].lower() == secret[i].lower():
           hint += guess[i]
        else:
            hint += "_"
    print("Hint: " , hint)

print("Game Over")
         

