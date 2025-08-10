from art import logo2
import random

level = input("choose level of game , hard or easy? ")
num_to_gess = random.randrange(0, 100)
if level.lower() == 'hard':
    chance = 5
else:
    chance = 10
is_game_over = False
while not is_game_over:
    your_gess = int(input("gess the Number: "))
    if your_gess > num_to_gess:
        chance -= 1
        print("It is Too high,gess again.")
    elif your_gess < num_to_gess:
        chance -=1
        print("It is Too Low, gess again.")
    else:
        print(f"You got it the number to gess was {num_to_gess}")
        is_game_over = True
    if chance == 0:
        is_game_over = True
