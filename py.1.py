import random
def game():
    player_choice=input("enter a choice(rock,paper,scissor):")
    c_choice=["rock","paper","scissor"]
    computer_choice=random.choice(c_choice)
    choices={"player":player_choice,"computer":computer_choice}
    return choices

    
def check_win(player,computer):
    print(f" you chose {player}, computer chose {computer}")
    if player == computer:
        return " it's a tie! "
    elif player == "rock":
        if computer == "scissor":
            return "player won"
        else:
            return "you lose"
    elif player == "paper":
        if computer == "scissor":
            return "player lose"
        else:
            return "you win"
    elif player == "scissor":
        if computer == "paper":
            return "you won"
        else:
            return "you lose"
choices= game()
result = check_win(choices["player"],choices["computer"])
print(result)
