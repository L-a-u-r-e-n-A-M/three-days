#First python game
#survive 3 days in the wilderness
import random

coat = False
food = 0
life = 1

print('''This game involves being stuck in the wilderness for 3 days. Pick an item to start the game with. 
To start with a coat, type in coat. To start with food (lasts one day) hit enter, then type in food.''')

answer = input()

if answer == 'coat':
    coat = True
    print ('You got a coat.')
elif answer == 'food':
    food = 1
    print('You got food.')

temperature= random.randint (-10,30)
print('You are stuck in the wilderness. It is currently ' + str(temperature) + ' degree(s) outside.')

chanceOfLightingFire = random.randint (1, 4)

if temperature <= 0 and coat == False:
    print('This is too cold for you. To light a fire, press enter, then type "light fire".')

    if input() == 'light fire' and chanceOfLightingFire == 1:
        print('You lit a fire. You are warm now.')
    elif input() == 'light fire' and chanceOfLightingFire != 1:
        print ('You were unable to light a fire. You froze.')
        life = 0
    elif input() != 'light fire':
        print('You chose not to light a fire. You froze.')
        life = 0

elif temperature >= 15 and coat == 1:
    print('You are hot. Take off your coat. Do you want to take it off? (Y or N).')
    answer = input()
    if answer == 'Y' or answer == 'y' or answer == 'yes' or answer == "Yes":
        print('You took off your coat')
    else:
        print('You overheated.')
        life = 0

hunger = 1
if not life == 0:
    print('You are hungry. If you have food, type "eat food". If not, type "look for food". You can still look for food if you have food.')

    input = input()
    if input == 'eat food' and food == 1:
        print('You ate food.')
        food = 0
        hunger = 0
    if input == 'eat food' and food != 1:
        print ('You do not have food. If you do not find and eat food by tomorrow, you will lose.')
chanceOfFindingFood = random.randint (1,3)
if not life == 0 and input() == 'look for food' and chanceOfFindingFood == 1:
    print ('You found food.')
    food = food + 1
    print('You are still hungry. Would you like to eat your food? If so, type "eat food".')
    if input() == 'eat food':
        print('You ate food.')
        hunger = 0
    else:
        print ('You did not eat food. If you do not eat food tomorrow, you will lose.')
if not life == 0 and input() == 'look for food' and chanceOfFindingFood != 1:
    print('You could not find food. If you do not eat food tomorrow, you will lose.')
    if food == 1:
        print ('To eat the food you have, type "eat food".')
        if input() == 'eat food':
            print('You ate food.')
            hunger = 0
if not life == 0:
    print ('Congratulations! You survived your first day. You will be rescued in 2 days, so keep on going!')
dayTwoTemperature = random.randint (-10, 30)
dayTwoTemperature = str(dayTwoTemperature)
food = str(food)
if not life == 0:
    hunger = hunger + 1
    print ('It is now day 2. It is currently ' + dayTwoTemperature + ' degrees outside. You are hungry. You have' + food + ' day(s) worth of food. If you would like to eat your food, type "eat food". If you would like to look for food, type "look for food".')
