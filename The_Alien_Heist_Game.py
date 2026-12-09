'''
Coded By: Arham Siddiqui
MacID: Sidda78
Student #: 400682644

This is a text-based heist game where you break into Area51 to rescue a captive alien. The fate of the alien depends on your decisions and a bit of your luck. Have Fun!
'''

import random




## Helping Functions
def print_story(choice):
    '''
    Takes the Users choice as a parameter and displays a corresponding message
    '''
    if choice == 1:
        print("You decide to hop into our tank and charge at full speed straight into the compound ")
    elif choice == 2:
        print("You decide to use our private jet and jump out while it's flying over the compound, you safely land in the compound")
    elif choice == 3:
        print("You decide to bring an electric dirt bike and jump over a sand dune straight into the compound")
    elif choice == 4:
        print("You decide to knock out a patrolling guard and change into his clothes and walk into the compound")
    elif choice == 5:
        print("You decide to wait for a military truck to pass by and hop in the back compartment, once in the compound you safely sneak out")
    elif choice == 6:
        print("You decide to wear a ghillie suit and sneak up to the fence, you have a pair of insulating gloves and you cut through the electric fence and enter the compound")

def print_signature():
    '''
    Takes no parameters, prints authors information
    '''
    print("Name: Arham Siddiqui")
    print("Student Number: 400682644")
    print("ENG 1P13: Integrated Cornerstone Design Projects in Engineering")
    print("Dr. Sam Scott")
    print("Fall 2026")





## Main Functions
def enter(choice,code):
    '''
    Takes in choice which is defined by the user and code which is a random integer between 100 and 999 as parameters. Function prints how many guards see the user and determines the clue based on the user's choices. Returns both the suspicion as well as the clue
    '''
    suspicion = 0
    for i in range(1,4):
        guard = random.randint(1,6)
        if guard > choice:
            suspicion += 1
    if choice >= 4:
        if code >= 100 and code <= 499:
            clue = -1
        else:
            clue = -2
    else:
        clue = code // 100
    print(f"A total of {suspicion} guards were alerted")
    return (suspicion,clue)


def side_room(investigate,code):
    '''
    Takes investigate as a boolean parameter, and code which is an integer. Function determines the suspicion gained from this scene based off of random number between 1 and 100 which is then divided by 20 and rounded up. Based on the random number "investigate_number" this function determines the clue the user gets. Prints a line based on the user's decision to search the room or not. At the end the suspicion gained from this scene and the clue is returned.
    '''


    if investigate:
        investigate_number = random.randint(1,100)
        suspicion = (investigate_number + 19) // 20
        print("You have entered the room and it looks to be a library, you start searching in old papers to find clues")
        if investigate_number >= 81 and investigate_number <= 100:
            clue = code
        elif investigate_number >=31 and investigate_number <= 80:
            clue = code % 10
        else:
            clue = -1
        return suspicion, clue
    else:
        clue = -1
        suspicion = 0
        print("You have decided to not take the risk and skip the room")
        return suspicion,clue

def crack_code(suspicion,code):
    '''
    This function takes the cumulative suspicion gained so far and the code as parameters. It determines the amount of guesses the user has to crack the code and assigns suspicion values accordingly. Returns the suspicion gained from this scene and if the code was cracked as a boolean.
    '''
    new_suspicion = 0
    cracked_code = False
    guesses = 10-suspicion
    print(f"You have time for {guesses} guesses")
    for attempt in range(1,guesses+1):
        code_guess = int(input("Please enter the code: "))
        if code_guess != code:
            new_suspicion += 1
            print(f"Attempt {attempt}: Guess = {code_guess}, incorrect")
        else:
            print(f"Attempt {attempt}: Guess = {code_guess}, correct")
            cracked_code = True
            break
    if cracked_code == False:
        new_suspicion += 3
    return new_suspicion,cracked_code


def escape(suspicion):
    '''
    This function takes in the suspicion gained so far as the parameter. Then Decides the amount of initial danger the user is in. The user makes a series of decisions with random integers deciding the consequences of each decision. The user gains both danger and progress.The Progress is returned.
    '''
    danger = suspicion // 3
    progress = 0
    while danger < 10 and progress < 10:
        action = input("Would you like to Run, Hide or Shortcut? : ")
        while action != "Run" and action != "Hide" and action !="Shortcut":
            print("Please enter either Run / Hide / Shortcut")
            action = input("Would you like to Run, Hide or Shortcut? : ")
        action_number = random.randint(1,100)
        if action == "Run":
            if action_number <= 60:
                progress += 1
                print(f"You run and no one sees you, Progress = {progress}, Danger = {danger}")
            else:
                progress+=1
                danger+=1
                print(f"You run but a guard sees you, Progress = {progress}, Danger = {danger}")
        elif action == "Hide":
            if action_number <=80:
                progress += 1
                print(f"You hide and are unnoticed, Progress = {progress}, Danger = {danger}")
            else:
                danger += 2
                print(f"You hide but someone sees you, Progress = {progress}, Danger = {danger}")
        elif action == "Shortcut":
            if action_number <=50:
                progress += 3
                print(f"You take the shortcut and get further from the guards, Progress = {progress}, Danger = {danger}")
            else:
                danger +=3
                print(f"The shortcut takes you to a dead end, the guards are catching up, Progress = {progress}, Danger = {danger}")
    return progress



def heist(name):
    '''
    This function assembles all other functions and includes story elements to tie everything together. Takes the users name as a parameter.
    '''
    retry = True
    while retry:
        print(f"Hello {name}, This is going to be the biggest heist in the last 1000 years and we need your help. We are breaking into Area 51 and extracting the Aliens held captive there, but there is one issue, we do not have much information on Area 51 so the heist will run fully from your decisions, no planning at all. Good luck!")
        code = random.randint(100,999)
        suspicion = 0
        if DEBUG:
            print(code)

        ## Displaying Choices to User
        print("You have arrived at the edge of the Area51 Restricted Zone")
        print("You have 6 ways to enter:")
        print("Choice 1: You hop into our tank and charge at full speed straight into the compound")
        print("Choice 2: You use our private jet and jump out while it is flying over the compound, you safely land in the compound")
        print("Choice 3: You bring an electric dirt bike and jump over a sand dune straight into the compound")
        print("Choice 4: You knock out a patrolling guard and change into his clothes and walk into the compound")
        print("Choice 5: You wait for a military truck to pass by and hop in the back compartment")
        print("Choice 6: You wear a ghillie suit and sneak up to the fence, you have a pair of insulating gloves and you cut through the electric fence and enter the compound")







        ## User Selects choice for method of entry

        choice = int(input("Enter your choice #: "))
        while choice < 1 or choice > 6:
            print("Invalid Entry, Enter a choice # between 1 and 6")
            choice = int(input("Enter your choice #: "))
        print_story(choice)
        suspicion_enter, clue_enter = enter(choice,code)
        suspicion += suspicion_enter

        print(f"Your current cumulative suspicion is {suspicion}")
        if clue_enter == -1:
            print(f"You find a ripped old report, it says Code is between 100 and 499 ")
        elif clue_enter == -2:
            print(f"You find a ripped old report, it says Code is between 500 and 999 ")
        else:
            print(f"You find a ripped old report, it says Code: {clue_enter} , but the last two digits are ripped. This means the first digit of the code is {clue_enter}")


        ## User decided whether to search side room or not

        investigate_choice = input("Would you like to search the side room? Enter Yes or No: ")
        while investigate_choice != "Yes" and investigate_choice != "No":
            print("Please enter either Yes or No ")
            investigate_choice = input("Would you like to search the side room? Enter Yes or No: ")
        if investigate_choice == "Yes":
            investigate = True
        else:
            investigate = False
        suspicion_side_room, clue_side_room = side_room(investigate,code)
        suspicion += suspicion_side_room

        print(f"Your current cumulative suspicion is {suspicion}")
        if clue_side_room == -1 and investigate_choice == "Yes":
            print("You found nothing and realize you wasted your time here and keep moving forward")
        elif clue_side_room == -1 and investigate_choice == "No":
            print("You decide searching the room isn't worth it and keep moving forward")
        elif clue_side_room == code:
            print(f"While searching you find a paper that says Code: {code}")
        else:
            print(f"The paper says Code: {clue_side_room} but the ten's and hundred's digit is scratched out. The code's last digit is {clue_side_room}")




        ## User Cracks the Code
        suspicion_crack_code, cracked = crack_code(suspicion,code)
        suspicion += suspicion_crack_code

        if cracked:
            print("You cracked the code! You grab the alien's hand and run!")
        else:
            print("You couldn't crack the code and the emergency lockdown protocol begins, you decide to leave the alien for today and begin your escape!")

        print(f"Your current cumulative suspicion is {suspicion}")


        ##Escape

        progress = escape(suspicion)
        if progress >= 10 and cracked:
            print("You outrun the guards and hide with the alien in the depth of the night!")
            retry = False
            return None
        elif progress >= 10 and not cracked:
            print("You outrun the guards and hide, but you left the alien behind.")
        else:
            print("While running the guards catch up to you and lock you up with the Alien")
        retry_status = input("Would you like to try again? Yes or No: ")
        while retry_status != "Yes" and retry_status != "No":
            print("Invalid Input, please enter Yes or No")
            retry_status = input("Would you like to try again? Yes or No: ")
        if retry_status == "Yes":
            retry = True
        else:
            retry = False

## Main Program
DEBUG = True
print_signature()
heist(input("Enter your name: "))
