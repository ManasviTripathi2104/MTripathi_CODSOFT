import random

def play_game():
    print("=======================================")
    print("  Welcome to Rock-Paper-Scissors Game! ")
    print("=======================================\n")
    print("Instructions: Type 'rock', 'paper', or 'scissors' to play.")
    print("To stop playing and see final scores, type 'quit'.\n")

    # Options available in the game
    choices = ['rock', 'paper', 'scissors']
    
    # Score Tracking
    user_score = 0
    computer_score = 0
    ties = 0

    while True:
        # 1. User Input with validation
        user_choice = input("Your choice (rock/paper/scissors): ").strip().lower()
        
        if user_choice == 'quit':
            break
            
        if user_choice not in choices:
            print("❌ Invalid input! Please choose rock, paper, or scissors.\n")
            continue

        # 2. Computer Selection
        computer_choice = random.choice(choices)
        
        # 3. Display Choices
        print(f"\n👉 You chose: {user_choice.capitalize()}")
        print(f"🤖 Computer chose: {computer_choice.capitalize()}")

        # 4. Game Logic & Score Tracking
        if user_choice == computer_choice:
            print("👔 It's a tie!")
            ties += 1
        elif (user_choice == 'rock' and computer_choice == 'scissors') or \
             (user_choice == 'scissors' and computer_choice == 'paper') or \
             (user_choice == 'paper' and computer_choice == 'rock'):
            print("🎉 You win this round!")
            user_score += 1
        else:
            print("💥 Computer wins this round!")
            computer_score += 1

        # Display Current Scoreboard
        print(f"--- Current Score | You: {user_score} | Computer: {computer_score} | Ties: {ties} ---\n")

        # 5. Play Again functionality
        play_again = input("Do you want to play another round? (yes/no): ").strip().lower()
        print("-" * 40)
        
        if play_again not in ['yes', 'y']:
            break

    # Final User Interface Shutdown
    print("\n=======================================")
    print("             GAME OVER                ")
    print("=======================================")
    print(f"Final Scores:\n🏆 You: {user_score}\n🤖 Computer: {computer_score}\n👔 Ties: {ties}")
    print("Thanks for playing! Goodbye!")

if __name__ == "__main__":
    play_game()