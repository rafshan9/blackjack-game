import random

print(r'''.------.            _     _            _    _            _    
|A_  _ |.          | |   | |          | |  (_)          | |   
|( \/ ).-----.     | |__ | | __ _  ___| | ___  __ _  ___| | __
| \  /|K /\  |     | '_ \| |/ _' |/ __| |/ / |/ _' |/ __| |/ /
|  \/ | /  \ |     | |_) | | (_| | (__|   <| | (_| | (__|   < 
'-----| \  / |     |_.__/|_|\__,_|\___|_|\_\ |\__,_|\___|_|\_\
      |  \/ K|                            _/ |                
      '------'                           |__/   ''')

#deal card function
def deal_card(cards_list):
    return random.choice(cards_list)

#calculate the score function for immediate blackjack and turning ace to 1
def calculate_score(hand):
    #chcek for blackjack (ace + 10 on first 2 cards)
    if sum(hand) == 21 and len(hand) == 2:
        return 0 #0 will represent blackjack
    score = sum(hand)

    #change ace to 1 if score is over 21
    if score > 21 and 11 in hand:
        hand_copy = list(hand)
        hand_copy.remove(11)
        hand_copy.append(1)
        score = sum(hand_copy) #new score with 1 instead of 11
    return score

#game setup
cards = [11, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10]
user_cards = []
computer_cards = []

#initial 2 cards for user and player
user_cards.append(deal_card(cards))
user_cards.append(deal_card(cards))
computer_cards.append(deal_card(cards))
computer_cards.append(deal_card(cards))

# Calculate initial scores
sum_user_cards = calculate_score(user_cards)
sum_computer_cards = calculate_score(computer_cards)

#view initial cards
print(f"Your initial cards are: {user_cards}")
print(f"Dealer's first card is: {computer_cards[0]}")

#main game logic
game_on = True
while game_on:

    # Check for immediate Blackjack
    if sum_user_cards == 0 or sum_computer_cards == 0:
        game_on = False # Game ends immediately
    else:
        # Ask user to hit or stand
        user_choice = input("Type 'y' to get another card, type 'n' to pass: ").lower()
        
        #Logic if user selects 'y'
        if user_choice == 'y':
            user_cards.append(deal_card(cards))
            sum_user_cards = calculate_score(user_cards)
            print(f"Your hand: {user_cards}, current score: {sum_user_cards}")
            
            if sum_user_cards > 21:
                print("You have gone bust!")
                game_on = False # Game over

        #Logic if user selects 'n'
        elif user_choice == 'n':
            print(f"You stand with: {user_cards} (Total: {sum_user_cards})")

            # Dealer's turn: must hit until 17 or more
            while sum_computer_cards < 17 and sum_computer_cards != 0:
                computer_cards.append(deal_card(cards))
                sum_computer_cards = calculate_score(computer_cards)
            
            print(f"Dealer's final hand: {computer_cards} (Total: {sum_computer_cards})")
            game_on = False # Game is over

# Final Win/Loss Logic 

if sum_user_cards == sum_computer_cards:
    print("It's a draw!")
elif sum_computer_cards == 0:
    print("Dealer has Blackjack! You lose.")
elif sum_user_cards == 0:
    print("Blackjack! You win!")
elif sum_user_cards > 21:
    print("You went bust! You lose.")
elif sum_computer_cards > 21:
    print("Dealer busts! You win!")
elif sum_user_cards > sum_computer_cards:
    print("You win!")
else: # This covers sum_computer_cards > sum_user_cards
    print("You lose.")


        

    