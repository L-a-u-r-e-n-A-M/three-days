#First python game: edited 4 years later

#IMPORTS
import random

#GLOBAL VARIABLES
isAlive: bool = True

hasCoat: bool = False
isCoatEquipped: bool = False

food: int = 0
hunger: int = 0

# FUNCTIONS

"""
Description:
    This is run at the end of each game.
    If the user wants to play again, the game function is run
    Otherwise, the program ends.

Returns: void
"""
def playAgain():

    print("Would you like to play again?")
    playAgain = yesOrNo()

    # the game is run if the user wants to play again
    if playAgain:
        game()

"""
Description: 
    This is run once each day. The temperature is somewhere between -10 and 30 degrees.
    If the temperature is below 0, the user does not have a coat, and they cannot set a fire, the game ends
    If the temperature is above 15 and the user is wearing a coat, the game ends

Returns: True if the game ends, false if the user survives
"""
def burnOrFreeze():
    # import relevant global variables
    global hasCoat
    global isCoatEquipped

    # this assumes the user has lost until proven otherwise.
    hasLost = True

    # informs user of temperature
    temperature = random.randint(-10, 30)
    print('You are stuck in the wilderness. It is currently ' + str(temperature) + ' degree(s) outside.')

    # informs user that it is cold, allows them to put on a coat or light a fire
    if temperature <= 0 and not isCoatEquipped:
        print("You are feeling cold.")

        if hasCoat:
            print("Would you like to put on your coat?")
            equipCoat: bool = yesOrNo()

            if equipCoat:
                isCoatEquipped = True
                print("You put on the coat.")


        if not isCoatEquipped:
            print("Would you like to try to light a fire?")

            lightFire: bool = yesOrNo()

            if lightFire:
                chanceOfLightingFire = random.randint (1, 4)

                if chanceOfLightingFire == 1:
                    print("You lit a fire. You are warm now.")
                else:
                    print("You were unable to light a fire. You froze.")
                    return hasLost

            else:
                print("You chose not to light a fire. You froze.")
                return hasLost

    # informs user that it is hot, allows them to take off their coat
    elif temperature >= 15 and isCoatEquipped:
        print("You are feeling hot. Do you want to take off your coat?")

        removeCoat: bool = yesOrNo()

        if removeCoat:
            isCoatEquipped = False
            print("You took off your coat.")

        else:
            print("You overheated.")
            return hasLost

    return not hasLost

"""
Description:
    This runs the 3 days of the game.
    If the player has lost the game, they are notified and the playAgain function is called
    If the player wins, they are notified and the playAgain function is called
Returns: True if the player loses the game, False if they win
"""
def game():
    gameStart()
    printStatus()

    # iterates through each day, informing the user what day they are on
    # breaks out of the function if the user loses
    for i in range(3):
        print("Day " + str(i + 1))
        pressEnter()

        hasLost = day()

        if hasLost:
            print("You lost the game.")
            playAgain()
            # the loop ends when the player loses
            return

    # if the function does not return early, this means the user has won
    print("You won the game!")
    playAgain()

"""
Description: Handles user input for yes or no questions
Returns: True if the user inputs 'Y', False if they input 'N'
"""
def yesOrNo():
    print("Type Y or N, then press enter.")
    userInput = input().upper().strip()

    while userInput != "Y" and userInput != "N":
        print("Invalid input. Please press Y or N, and then press enter.")
        userInput = input().upper().strip()

    if userInput == "Y":
        return True
    else:
        return False

"""
Description: A simple way to break up the game by pausing until the user presses ENTER

Returns: void
"""
def pressEnter():
    input("Press enter to continue...")

"""
Description: Goes through the actions of each day

Returns: True if the player loses, False if they win
"""
def day():
    hasLost: bool = burnOrFreeze()

    if hasLost:
        return hasLost

    hasLost = findFood()
    return hasLost

"""
Description: Increases hunger, allows the user to look for food and eat food, informs the user if they starve

Returns: True if the player loses, False if they win
"""
def findFood():
    # imports necessary global variables
    global food
    global hunger

    # increases hunger, informs the user, and prints status so the user can see their hunger increased
    hunger += 1
    print("You are hungry.")
    printStatus()

    # Allows the user to look for food. There is a 1 in 3 chance of success
    print("Would you like to look for food? (Y or N)")
    lookForFood = yesOrNo()

    if lookForFood:
        chanceOfFindingFood = random.randint(1,3)

        if chanceOfFindingFood == 1:
            food += 1
            print("You found food")

        else:
            print("You did not find food")

    printStatus()

    if food == 0:
        print("You have no food, and cannot eat.")

    # allows the user to eat as much food as they have
    while food > 0:
        print("Would you like to eat food?")

        eatFood: bool = yesOrNo()

        if eatFood:
            if hunger > 0:
                print("You eat food")
                food -= 1
                hunger -= 1
            else:
                print("You are already full!")
            printStatus()

        else:
            break

        printStatus()

    # if the user is hungry, a warning is issued
    if hunger == 1:
        print("You have 1/2 hunger. If you do not eat food tomorrow, you will lose.")

    # if the user is still hungry and cannot find food, the game is over
    if hunger == 2:
        print("You starved to death")
        hasLost:bool = True
        return hasLost

    hasLost: bool = False
    return hasLost

"""
Description: 
    Sets variables to default values, gives the user an intro to the game and allows them to select their starter item

Returns: void
"""
def gameStart():
    # gets global variables and sets them to starting values
    global isAlive
    global hasCoat
    global isCoatEquipped
    global food
    global hunger

    isAlive = True
    hasCoat = False
    isCoatEquipped = False
    food = 0
    hunger = 0

    # allows user to pick starter item
    print('''This game involves being stuck in the wilderness for 3 days. Pick an item to start the game with. 
    To start with a coat, type in "COAT", and press enter. To start with food, type in "FOOD", and press enter.''')

    userInput: str = input().upper().strip()

    # input validation loop
    while userInput != "COAT" and userInput != "FOOD":
        print("Invalid input. Please press COAT or FOOD, and then press enter.")
        userInput = input().upper().strip()

    # gives the user a coat and equips it if the user wants
    if (userInput == "COAT"):
        hasCoat = True

        print ("You got a coat. Would you like to put it on?")

        equipCoat: bool = yesOrNo()

        if equipCoat:
            print("You put on the coat.")
            isCoatEquipped = True

        else:
            print("You decided not to put on the coat.")

    else:
        print("You got food.")
        food += 1

"""
Description: Informs user of their current status (do they have a coat, how much food do they have, etc)

Returns: void
"""
def printStatus():
    global hasCoat
    global isCoatEquipped
    global food
    global hunger

    print("---------------------")
    print("Player Stats:")
    print()

    print("Food:   " + str(food) + " days worth")
    print("Hunger: " + str(hunger) + "/2")

    # informs the player whether they have a coat, and if it is equipped
    print("Coat:  ", end=" ")
    if hasCoat and isCoatEquipped:
        print("ON")
    elif hasCoat and not isCoatEquipped:
        print("OFF")
    else:
        print("No coat")

    print("---------------------")

    pressEnter()

# ENTRY POINT TO THE CODE
game()