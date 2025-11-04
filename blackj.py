import random

print(r'''.------.            _     _            _    _            _    
|A_  _ |.          | |   | |          | |  (_)          | |   
|( \/ ).-----.     | |__ | | __ _  ___| | ___  __ _  ___| | __
| \  /|K /\  |     | '_ \| |/ _' |/ __| |/ / |/ _' |/ __| |/ /
|  \/ | /  \ |     | |_) | | (_| | (__|   <| | (_| | (__|   < 
'-----| \  / |     |_.__/|_|\__,_|\___|_|\_\ |\__,_|\___|_|\_\
      |  \/ K|                            _/ |                
      '------'                           |__/   ''')

i = random.randint(1,10)
j = random.randint(1,10)
k = random.randint(1,10)
l = random.randint(1,10)

user_cards = [i, j]
computer_cards = [k, l]
print(f"Your cards: {user_cards}")

print(f"Computer's first card: {computer_cards[0]}") 

sum_user_cards = sum(user_cards)
sum_computer_cards = sum(computer_cards)
game_on = True
while game_on:

    user_choice = input("Type 'y' to get another card, type 'n' to pass: ").lower()
    
    #logic if user selects yes
    if user_choice == 'y':
        user_cards.append(random.randint(1,10))
        sum_user_cards = sum(user_cards)
        print(user_cards)
        if sum_user_cards > 21:
            print("You have gone bust")
            break


    # Logic if user selects no
    if user_choice == 'n':
        print(f"You stand with: {user_cards} (Total: {sum_user_cards})")

        # Dealer's turn: must hit until 17 or more
        while sum_computer_cards < 17:
            computer_cards.append(random.randint(1, 10))
            sum_computer_cards = sum(computer_cards)  # Recalculate sum
        
        print(f"Dealer's final hand: {computer_cards} (Total: {sum_computer_cards})")

        # Final Win/Loss Logic      
        if sum_computer_cards > 21:
            print("Dealer busts! You win!")
        elif sum_user_cards > 21:
            print("You've already gone bust! You lose.")
        elif sum_user_cards > sum_computer_cards:
            print("You win!")
        elif sum_computer_cards > sum_user_cards:
            print("You lose.")
        else:
            print("It's a draw!")

        # Game is over, so stop the main loop
        game_on = False
        
            
            
    
    


        

