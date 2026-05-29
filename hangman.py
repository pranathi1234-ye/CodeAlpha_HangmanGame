import random

stages = [
    '''
    --------
    |      |
    |
    |
    |
    |
    --------
    ''',
    '''
    --------
    |      |
    |      O
    |
    |
    |
    --------
    ''',
    '''
    --------
    |      |
    |      O
    |      |
    |
    |
    --------
    ''',
    '''
    --------
    |      |
    |      O
    |     /|
    |
    |
    --------
    ''',
    '''
    --------
    |      |
    |      O
    |     /|\\
    |
    |
    --------
    ''',
    '''
    --------
    |      |
    |      O
    |     /|\\
    |     /
    |
    --------
    ''',
    '''
    --------
    |      |
    |      O
    |     /|\\
    |     / \\
    |
    --------
    '''
]

categories = {
    "Fruits": {
        "easy": ["apple", "mango", "grape"],
        "medium": ["banana", "orange", "papaya"],
        "hard": ["pineapple", "watermelon", "strawberry"]
    },

    "Animals": {
        "easy": ["tiger", "zebra", "horse"],
        "medium": ["elephant", "giraffe", "penguin"],
        "hard": ["chimpanzee", "crocodile", "hippopotamus"]
    },

    "Countries": {
        "easy": ["india", "china", "japan"],
        "medium": ["canada", "brazil", "germany"],
        "hard": ["australia", "argentina", "kazakhstan"]
    }
}


play_again = True

while play_again:

    print("\n🎮 WELCOME TO HANGMAN GAME 🎮")

    
    print("\nChoose a Category:")
    print("1. Fruits")
    print("2. Animals")
    print("3. Countries")

    category_choice = input("Enter choice (1/2/3): ")

    if category_choice == "1":
        category = "Fruits"

    elif category_choice == "2":
        category = "Animals"

    elif category_choice == "3":
        category = "Countries"

    else:
        print("Invalid choice! Default category selected: Fruits")
        category = "Fruits"

    print("\nChoose Difficulty:")
    print("1. Easy")
    print("2. Medium")
    print("3. Hard")

    difficulty_choice = input("Enter choice (1/2/3): ")

    if difficulty_choice == "1":
        difficulty = "easy"

    elif difficulty_choice == "2":
        difficulty = "medium"

    elif difficulty_choice == "3":
        difficulty = "hard"

    else:
        print("Invalid choice! Default difficulty selected: Easy")
        difficulty = "easy"

    chosen_word = random.choice(categories[category][difficulty])

    
    display = []

    for letter in chosen_word:
        display.append("_")

    lives = 6
    game_over = False
    guessed_letters = []
    score = 0

    print(f"\n📂 Category: {category}")
    print(f"⚡ Difficulty: {difficulty.capitalize()}")

    
    while not game_over:

        print(stages[6 - lives])

        print("\nWord:", " ".join(display))

        guess = input("Guess a letter: ").lower()

        if guess in guessed_letters:
            print("⚠ You already guessed that letter!")
            continue

        guessed_letters.append(guess)

        correct_guess = False

        
        for position in range(len(chosen_word)):

            letter = chosen_word[position]

            if letter == guess:
                display[position] = guess
                correct_guess = True
                score += 10

        
        if not correct_guess:
            lives -= 1
            score -= 5
            print("❌ Wrong guess!")
            print("❤️ Lives left:", lives)

        if "_" not in display:
            game_over = True
            print("\n🎉 CONGRATULATIONS! YOU WIN!")
            print("🏆 Your Score:", score)
            print("✅ The word was:", chosen_word)

       
        if lives == 0:
            game_over = True
            print(stages[6])
            print("\n💀 GAME OVER!")
            print("❌ The word was:", chosen_word)
            print("🏆 Your Score:", score)

    
    again = input("\nDo you want to play again? (yes/no): ").lower()

    if again != "yes":
        play_again = False
        print("\n👋 Thanks for playing Hangman Game!")