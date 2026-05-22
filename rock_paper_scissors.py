# rock_paper_scissors.py - Client 15
import random

def start_game():
    print("■■■■■")
    print("Welcome to the Rock, Paper, Scissors Game!")
    print("■■■■■")
    
    options_list = ["rock", "paper", "scissors"]
    
    while True:
        # Accept student friendly keyboard inputs
        user_action = input("Choose rock, paper, or scissors (or enter 'stop' to close): ").strip().lower()
        
        if user_action == 'stop':
            print("Game terminated. Thank you for playing!")
            break
            
        if user_action not in options_list:
            print("Selection error. Please check your spelling and try again.\n")
            continue
            
        # Let the computer make a choice
        computer_pick = random.choice(options_list)
        print("Your Selection: " + user_action)
        print("Computer Selection: " + computer_pick)
        
        # Simple logical checks to determine game outcomes
        if user_action == computer_pick:
            print("Result: This round is a draw match!")
        elif (user_action == "rock" and computer_pick == "scissors") or \
             (user_action == "scissors" and computer_pick == "paper") or \
             (user_action == "paper" and computer_pick == "rock"):
            print("Result: Excellent! You beat the computer!")
        else:
            print("Result: The computer wins this round.")
        print("■■■■■\n")

if __name__ == '__main__':
    start_game()
