import random

def hangman():
    # Predefined list of words
    words = ["python", "chatbot", "hangman", "simple", "random"]
    
    # Randomly choose a word
    word = random.choice(words)
    guessed_word = ["_"] * len(word)  # display as underscores
    guessed_letters = []  # keep track of guessed letters
    attempts = 6  # max incorrect guesses
    
    print("🎮 Welcome to Hangman!")
    print("Guess the word, one letter at a time.")
    print(" ".join(guessed_word))
    
    while attempts > 0 and "_" in guessed_word:
        guess = input("Enter a letter: ").lower()
        
        # Validation: single letter only
        if len(guess) != 1 or not guess.isalpha():
            print("❌ Please enter a single letter.")
            continue
        
        if guess in guessed_letters:
            print("⚠ You already guessed that letter.")
            continue
        
        guessed_letters.append(guess)
        
        if guess in word:
            print("✅ Correct guess!")
            for i in range(len(word)):
                if word[i] == guess:
                    guessed_word[i] = guess
        else:
            attempts -= 1
            print(f"❌ Wrong guess! Attempts left: {attempts}")
        
        print(" ".join(guessed_word))
    
    if "_" not in guessed_word:
        print("🎉 Congratulations! You guessed the word:", word)
    else:
        print("💀 Game Over! The word was:", word)

# Run the game
hangman()