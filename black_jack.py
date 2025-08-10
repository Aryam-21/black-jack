from art import logo
import random
def deal_cards():
    cards = [11, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10]
    card = random.choice(cards)
    return card
def calculate_sum(card_list):
    if 11 in card_list and sum(card_list) > 21:
        card_list.remove(11)
        card_list.append(1)
    return sum(card_list)
def compare_cards(user_score, computer_score):
    if user_score > 21 and computer_score > 21:
        return "You went over, you lose."
    if user_score == computer_score:
        return ("Draw game, you both got the same number.")
    elif user_score > 21:
        return "YOU went over, you lose."
    elif computer_score > 21:
        return "Opponent went over, You win."
    elif computer_score == 21:
        return "You lose, Opponent got Black Jack."
    elif user_score == 21:
        return "You win, you got Black Jack."
    elif user_score > computer_score:
        return "You win"
    else:
        return "You lose."
def play_game():
    user_cards = []
    computer_cards = []
    is_game_on = True
    while is_game_on:
        for _ in range(2):
            if len(user_cards) < 2 and len(computer_cards) < 2:
                user_cards.append(deal_cards())
                computer_cards.append(deal_cards())
        user_score = calculate_sum(user_cards)
        computer_score = calculate_sum(computer_cards)
        print(f"You have on your hand: {user_cards} with score {user_score}")
        print(f"Computer have: {computer_cards[0]}")
        choice = input("Do you want to continue?")
        if user_score >= 21 or computer_score == 21:
            is_game_on = False
        else:
            if choice.lower() == 'yes':
                user_cards.append(deal_cards())
                user_score = calculate_sum(user_cards)
            else:
                is_game_on = False
            if computer_score < 17:
                computer_cards.append(deal_cards())
                computer_score = calculate_sum(computer_cards)
            print(f"You have on your hand: {user_cards} with score {user_score}")
            print(f"Computer have: {computer_cards} with score {computer_score}")
            print(compare_cards(user_score, computer_score))
while input("Do you want to play Black Jack game? ").lower() == 'yes':
    play_game()


