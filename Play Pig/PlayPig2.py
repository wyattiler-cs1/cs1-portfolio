#PlayPig2.py

"""This program is the game of PlayPig!
Players roll 2 dice and adds their totals. 
If a player rolls two sixes that roll is worth 24 instead of 12.
You keep rolling until you get a total over 100,
Except if you roll 2 before reaching 100.
You win if you are the first to reach 100."""

import random

def roll_2_dice():
    die1 = random.randrange(1,7)
    die2 = random.randrange(1,7)
    print(f"You rolled a {die1} and a {die2}. Points earned: {die1 + die2}.")
    return die1 + die2

def playpig():
    total = 0        
    roll_count = []
    while total < 100:
        choice = input("Press ENTER to roll or type STOP:")
        if choice == "STOP":
            roll_count = []
            break
        else:
            dice_total = roll_2_dice()
            if dice_total == 12:
                dice_total = 24
                total += dice_total
                roll_count += [dice_total]
                print("Double sixes! Points earned: 24")
            elif dice_total == 2:
                print("You lose!")
                roll_count = []
                break
            else:
                total += dice_total
                roll_count += [dice_total]
                print(f"Your total is {total}")
    turns = len(roll_count)
    return turns, roll_count

print("Welcome to PlayPig!")


playercount = int(input("How many players?\t"))

players = 0
playerlist = []
player_turnlist = []
player_winlist = []
while players < playercount:
    players += 1
    player_name = input(f"Enter player {players} name:\t")
    playerlist += [player_name]


for player in playerlist:
    print(f"\n{player}, it's your turn!")
    player_turn, player_rolls = playpig() 
    player_turnlist += [player_turn]
    player_winlist += [player_rolls]


print("\nRESULTS:")

for i in range(len(playerlist)):
    if player_winlist[i] == []:
        print(f"{playerlist[i]}: Did not win.")
        player_turnlist[i] = 100
    else :
        print(f"{playerlist[i]}: {player_winlist[i]}")
x = min(player_turnlist)
print(x)
y = player_turnlist.index(x)
print(f"The winner is {playerlist[y]} in {x} rolls!")



