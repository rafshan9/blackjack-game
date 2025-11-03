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


    #logic if user selects no
    if user_choice == 'n':
        print(user_cards)
        #dealer shows his cards
        print(computer_cards)
        #if sum of dealer cards less than 16 dealer takes another card
        if sum_computer_cards < 16:
            computer_cards.append(random.randint(1,10))
        #checks if it is more than 17 now
        if sum_computer_cards > 17:
            print(computer_cards)
            
            
    
    #win logic
    if sum_user_cards > sum_computer_cards:
        print("You won!")
        game_on = False
    else:
        print("You lose")
        game_on = False
        


        

