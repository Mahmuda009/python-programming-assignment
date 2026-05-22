# number_guessing.py - Client 15
import random

def guess_game():
    print("■■■■■")
    print("Welcome to the Secret Number Finder!")
    print("I have generated a random tracking number from 1 to 100.")
    print("■■■■■")
    
    secret_number = random.randint(1, 100)
    count_attempts = 0
    
    while True:
        try:
            player_guess = int(input("What is your guess? "))
            count_attempts = count_attempts + 1
            
            if player_guess == secret_number:
                print(f"Brilliant! You guessed the secret number in {count_attempts} attempts!")
                break
            elif player_guess > secret_number:
                print("Hint: That guess is too high! Try down.")
            else:
                print("Hint: That guess is too low! Try up.")
                
        except ValueError:
            print("Format problem. You must input whole integer numbers only.")

if __name__ == '__main__':
    guess_game()
