import random

def display_welcome():
    """Display welcome message and game rules"""
    print("=" * 50)
    print("🎯 WELCOME TO THE NUMBER GUESSING GAME! 🎯")
    print("=" * 50)
    print("Try to guess the secret number!")
    print("Good luck and have fun!")
    print()

def choose_difficulty():
    """Let player choose difficulty level"""
    print("Choose your difficulty level:")
    print("1. Easy (1-10, unlimited guesses)")
    print("2. Medium (1-20, 7 guesses)")
    print("3. Hard (1-50, 5 guesses)")
    print("4. Expert (1-100, 3 guesses)")
    
    while True:
        try:
            choice = int(input("Enter your choice (1-4): "))
            if choice == 1:
                return 10, float('inf'), "Easy"
            elif choice == 2:
                return 20, 7, "Medium"
            elif choice == 3:
                return 50, 5, "Hard"
            elif choice == 4:
                return 100, 3, "Expert"
            else:
                print("Please enter a number between 1 and 4!")
        except ValueError:
            print("Please enter a valid number!")

def get_player_guess(max_number):
    """Get and validate player's guess"""
    while True:
        try:
            guess = int(input(f"Enter your guess (1-{max_number}): "))
            if 1 <= guess <= max_number:
                return guess
            else:
                print(f"Please enter a number between 1 and {max_number}!")
        except ValueError:
            print("Please enter a valid number!")

def calculate_score(attempts, max_attempts, difficulty):
    """Calculate score based on attempts and difficulty"""
    if difficulty == "Easy":
        base_score = 50
    elif difficulty == "Medium":
        base_score = 100
    elif difficulty == "Hard":
        base_score = 200
    else:  # Expert
        base_score = 500
    
    # Bonus for fewer attempts
    if max_attempts != float('inf'):
        bonus = max(0, (max_attempts - attempts) * 10)
    else:
        # For unlimited attempts, give bonus based on how quickly they guessed
        bonus = max(0, (20 - attempts) * 5) if attempts <= 20 else 0
    
    return base_score + bonus

def play_game():
    """Main game logic"""
    max_number, max_attempts, difficulty = choose_difficulty()
    secret_number = random.randint(1, max_number)
    attempts = 0
    
    print(f"\n🎮 Difficulty: {difficulty}")
    print(f"🎯 Guess the number between 1 and {max_number}")
    if max_attempts != float('inf'):
        print(f"⏰ You have {max_attempts} attempts")
    print()
    
    while attempts < max_attempts:
        attempts += 1
        guess = get_player_guess(max_number)
        
        if guess == secret_number:
            print("\n🎉 You guessed the correct number! 🎉")
            score = calculate_score(attempts, max_attempts, difficulty)
            print(f"✨ Amazing! You got it in {attempts} attempt(s)!")
            print(f"🏆 Your score: {score} points")
            return True, score
        else:
            print("❌ Sorry, you guessed the wrong number.")
            
            # Give hints
            if guess < secret_number:
                print("📈 Hint: The secret number is HIGHER!")
            else:
                print("📉 Hint: The secret number is LOWER!")
            
            remaining = max_attempts - attempts
            if remaining > 0 and max_attempts != float('inf'):
                print(f"🔄 You have {remaining} attempt(s) left.")
            elif max_attempts != float('inf'):
                print(f"💔 Game Over! The secret number was {secret_number}")
                return False, 0
            
            print()
    
    return False, 0

def display_high_scores(scores):
    """Display top 5 high scores"""
    if not scores:
        print("No high scores yet!")
        return
    
    print("\n🏆 HIGH SCORES 🏆")
    print("-" * 30)
    sorted_scores = sorted(scores, reverse=True)
    for i, score in enumerate(sorted_scores[:5], 1):
        print(f"{i}. {score} points")

def main():
    """Main program loop"""
    high_scores = []
    total_games = 0
    games_won = 0
    
    display_welcome()
    
    while True:
        won, score = play_game()
        total_games += 1
        
        if won:
            games_won += 1
            high_scores.append(score)
            print(f"\n📊 Your Statistics:")
            print(f"Games played: {total_games}")
            print(f"Games won: {games_won}")
            print(f"Win rate: {(games_won/total_games)*100:.1f}%")
        
        print("\n" + "="*50)
        print("What would you like to do?")
        print("1. Play again")
        print("2. View high scores")
        print("3. Quit game")
        
        while True:
            choice = input("Enter your choice (1-3): ").strip()
            if choice == "1":
                print("\n" + "="*50)
                break
            elif choice == "2":
                display_high_scores(high_scores)
                continue
            elif choice == "3":
                print("\n👋 Thanks for playing! Goodbye!")
                print(f"📈 Final Statistics:")
                print(f"Total games played: {total_games}")
                print(f"Games won: {games_won}")
                if total_games > 0:
                    print(f"Overall win rate: {(games_won/total_games)*100:.1f}%")
                if high_scores:
                    print(f"Highest score: {max(high_scores)} points")
                return
            else:
                print("Please enter 1, 2, or 3!")

if __name__ == "__main__":
    main()
