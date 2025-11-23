from random import randint, choice
from pathlib import Path
import json
import operator

def main():
    main_menu()
    
def main_menu():
    running = True
    leaderboard = load_leaderboard()
    while running:
        user_choice = verify_input("1. Start game\n2. Leaderboard\n3. Exit game\n", ("1", "2", "3"))
        if user_choice == "1":
            print("Starting game...")
            score = game_loop()
            if score:
                save_score(leaderboard, score)
        if user_choice == "2":
            print("Loading leaderboard...")
            leaderboard_menu(leaderboard)
            
        elif user_choice == "3":
            print("Closing program...")
            running = False
        else:
            print("invalid input! Try again.")

def leaderboard_menu(leaderboard):
    for high_score in leaderboard:
        name, score = high_score["name"], high_score["score"]
        print(f"{name} --- {score}")
    while True:
        if verify_input("Type Quit when you want to return to main menu\n", ("quit",)) == "quit":
           return
        
    
    
def load_leaderboard():
    """Loads leaderboard.json or creates it if missing."""
    if Path("leaderboard.json").exists():
        with open("leaderboard.json") as file:
            leaderboard = json.load(file)
            print("Loaded leaderboard.")
    else:
        leaderboard = [{"name": "John Doe", "score": 100}]
        with open("leaderboard.json", "w") as file:
            json.dump(leaderboard, file)
        print("Created a new leaderboard file.")

    return leaderboard
    
def save_score(leaderboard, score):
    if len(leaderboard) >= 10 and leaderboard[-1]["score"] >= score:
        print("You did not make it to the leaderboard :(")
    else:
        print("Hurray you made it to the leaderboard!")
        name = ask_name(leaderboard)
        high_score = {"score" : score, "name" : name}
        leaderboard.append(high_score)
        leaderboard.sort(key = lambda x : x["score"], reverse=True)
        del leaderboard[10:]
        with open("leaderboard.json", "w") as file:
            json.dump(leaderboard, file, indent=4)
                  
def game_loop():
    round_num = 0
    score = 0
    print("***WELCOME TO SIMPLE MATH***\nGoal of the game is to solve simple math expression\nType quit if you want to exit game.\n")
    while round_num <= 9:
        round_num += 1
        expression, ans = generate_expression()
        user_choice = verify_input(f"{expression}\n",("quit", str(ans)))
        
        if user_choice == "quit":
            print("Quiting game...")
            return False
        elif user_choice:
            print("Correct!")
            score = score + 50 
        else:
            print("Incorrect!")
    print(f"Game ended!\nYour Score was {score}/500\n")
    return score
    
def generate_expression():
    operators = {
        "+" : operator.add,
        "-" : operator.sub,
        "*" : operator.mul,
    }
    
    op_symbol = choice(list(operators.keys()))
    op_func = operators[op_symbol]
    a = randint(1, 50)
    b = randint(1, 50)
  
    if op_symbol == "*":
        b = randint(1, 10)
          
    if a < b:
        a, b = b, a
            
    expression = f"{a} {op_symbol} {b}"
    result = op_func(a,b)
    
    return expression, result
    
def ask_name(leaderboard):
    while True:
        name = input("Please enter your name.\n")
        if 0 < len(name) <= 16:
            return name
        else:
            print("name has to have atleast 1 character and it can't be more than 16 characters long\n")
    
def verify_input(promt, valid_options):
    user_choice = input(promt).strip().lower()
    
    if user_choice in valid_options:
        return user_choice
    else:
        return False
       

if __name__ == "__main__":
    main()