import random

def hangman():
    # Predefined word list
    words = ["python", "java", "program", "coding", "hangman"]
    
    # Randomly choose a word
    word = random.choice(words)
    guessed = ["_"] * len(word)   # List of underscores
    attempts = 6                  # Allowed wrong guesses
    guessed_letters = []          # Track already guessed letters
    
    print("🎮 Welcome to Hangman!")
    print("Word to guess:", " ".join(guessed))
    
    while attempts > 0 and "_" in guessed:
        guess = input("\nGuess a letter: ").lower()
        
        # Input validation
        if len(guess) != 1 or not guess.isalpha():
            print("⚠️ Please enter a single letter.")
            continue
        if guess in guessed_letters:
            print("⚠️ You already guessed that letter.")
            continue
        
        guessed_letters.append(guess)
        
        if guess in word:
            # Reveal the guessed letter in the word
            for i in range(len(word)):
                if word[i] == guess:
                    guessed[i] = guess
            print("✅ Good guess!")
        else:
            attempts -= 1
            print(f"❌ Wrong guess! Attempts left: {attempts}")
        
        print("Word to guess:", " ".join(guessed))
    
    # End of game result
    if "_" not in guessed:
        print("\n🎉 Congratulations! You guessed the word:", word)
    else:
        print("\n💀 Game Over! The word was:", word)

# Run the game
hangman()
