'''
Arham Siddiqui
Sidda78
400682644

Computing Assignment 1: A hide and seek game where a player hides a target on the screen and a second player has 4 guesses to find the hidden target
'''

# Import the turtle module
import turtle
# Constants
SCREEN_WIDTH = 900
SCREEN_HEIGHT = 450
WINDOW_TITLE = "Hide and Seek"

# Set up the screen object
turtle.setup(SCREEN_WIDTH, SCREEN_HEIGHT)
screen = turtle.Screen()
screen.title(WINDOW_TITLE)

# Create the turtle objects
t = turtle.Turtle()
t2 = turtle.Turtle() # Creates another turtle object
## Start of your code
##Import Modules
import random as rand
import math
import time

SEACOLOUR = "#006994"






## Define Functions for Aesthetics
def splash():
    '''Creates a splash screen, displaying the instructions of the game and a 15 second timer to when the game starts, takes no parameters'''
    screen.tracer(0)
    screen.bgcolor("Blue")
    t.up()
    t.goto(0,100)
    t.write("Hide and SEAk", align = "center", font = ("Comic Sans MS",35, "bold"))
    t.goto(0,60)
    t.write("Instructions:", align = "center", font = ("Comic Sans MS",20, "bold"))
    t.goto(0,30)
    t.write("Player 1 will choose a location for a secret target within the game area", align = "center", font = ("Comic Sans MS",13, "bold"))
    t.goto(0,0)
    t.write("while player 2 looks away until the flashing target disappears", align = "center", font = ("Comic Sans MS",13, "bold"))
    t.goto(0,-30)
    t.write("Player 2 will get 4 chances to guess the location of this target by entering coordinates into a text box", align = "center", font = ("Comic Sans MS",13, "bold"))
    t.goto(0,-60)
    t.write("After each guess, player 2 will be given points based on their guess's proximity to the target", align = "center", font = ("Comic Sans MS",13, "bold"))
    t.hideturtle()
    for i in range (15,-1,-1): #This for loop creates the countdown timer
        t2.up()
        t2.goto(0,-90)
        t2.hideturtle()
        t2.write(f"{i}", align = "center", font = ("Comic Sans MS",13, "bold"))
        time.sleep(1)
        screen.update()
        t2.clear()
    t2.hideturtle()
    screen.update()
    t.clear()



def bubble():
    '''Draws a random amount of bubbles of different sizes at random locations, takes no parameters'''
    nBubble = rand.randint(8,15)
    t.pencolor("Gray")
    screen.tracer(0)
    for i in range(nBubble):
        t.setheading(0)
        t.width(5)
        bubbleSize = rand.randint(2,7)
        t.up()
        xBubble = rand.randint(-360,360)
        yBubble = rand.randint(-200,200)
        t.goto(xBubble,yBubble)
        t.down()
        t.circle(5 * bubbleSize)
        t.up()
        t.width(2)
        t.left(90)
        t.forward(8*bubbleSize)
        t.left(90)
        t.forward(2*bubbleSize)
        t.down()
        t.circle(bubbleSize)
        t.right(180)
    t.pencolor("Black")
    t.hideturtle()
    screen.update()


def fish():
    ''' Creates the fish drawings of different sizes and colours at random locations, takes no parameters'''
    screen.tracer(0)
    nFish = rand.randint(3,7) #Generates the number of fish as a random number between 3 and 7
    for i in range (nFish):
        xFish = rand.randint(-360,360)
        yFish = rand.randint(-200,200) # Random X and Y locations for the fish
        size = rand.randint(4,12) / 10 # Randomly generates a number between 4 and 12 to scale the fish size by 0.4x to 1.2x
        colour = rand.choice(["Red","Orange","Green","Pink","Purple","Coral","Yellow"])
        t.up()
        t.goto(xFish,yFish)
        t.fillcolor(colour)
        t.begin_fill()
        t.down()
        t.pencolor("Black")
        t.right(30)
        t.forward(20 * size)
        t.right(120)
        t.forward(20 * size)
        t.left(150)
        t.forward(20 * size)
        for j in range (4):
            t.right(90)
            t.forward(3 * size)
            t.left(90)
            t.forward(3 * size)
        t.forward(40*size)
        for j in range(4):
            t.left(90)
            t.forward(3* size)
            t.right(90)
            t.forward(3* size)
        t.left(150)
        t.forward(25*size)
        t.right(120)
        t.forward(25*size)
        t.left(150)
        for j in range(4):
            t.right(90)
            t.forward(3*size)
            t.left(90)
            t.forward(3*size)
        t.forward(40*size)
        for j in range(4):
            t.left(90)
            t.forward(3*size)
            t.right(90)
            t.forward(3*size)
        t.forward(20*size)
        t.goto(xFish,yFish)
        t.end_fill()
        t.up()
        t.goto(xFish + 65*size, yFish+ 12*size)
        t.down()
        t.fillcolor("black")
        t.begin_fill()
        t.circle(3*size)
        t.end_fill()
        t.right(180)
        screen.update()
        t.hideturtle()


def invertedFish():
    '''Creates the inverted fish drawings of different sizes and colours at random locations, takes no parameters '''
    screen.tracer(0)
    nFish = rand.randint(3,7)
    t.right(180)
    for i in range (nFish):
        xFish = rand.randint(-360,360)
        yFish = rand.randint(-200,200)
        colour = rand.choice(["Red","Orange","Green","Pink","Purple","Coral","Yellow"])
        size = rand.randint(4,12) / 10
        t.up()
        t.goto(xFish,yFish)
        t.fillcolor(colour)
        t.begin_fill()
        t.down()
        t.pencolor("Black")
        t.right(30)
        t.forward(20*size)
        t.right(120)
        t.forward(20*size)
        t.left(150)
        t.forward(20*size)
        for j in range (4):
            t.right(90)
            t.forward(3*size)
            t.left(90)
            t.forward(3*size)
        t.forward(40*size)
        for j in range(4):
            t.left(90)
            t.forward(3*size)
            t.right(90)
            t.forward(3*size)
        t.left(150)
        t.forward(25*size)
        t.right(120)
        t.forward(25*size)
        t.left(150)
        for j in range(4):
            t.right(90)
            t.forward(3*size)
            t.left(90)
            t.forward(3*size)
        t.forward(40*size)
        for j in range(4):
            t.left(90)
            t.forward(3*size)
            t.right(90)
            t.forward(3*size)
        t.forward(20*size)
        t.goto(xFish,yFish)
        t.end_fill()
        t.up()
        t.goto(xFish - 65*size, yFish + 15*size)
        t.down()
        t.fillcolor("black")
        t.begin_fill()
        t.circle(3*size)
        t.end_fill()
        t.right(180)
        screen.update()


def background():
    ''' Calls all functions related to the background and sets background colour, takes no parameters'''
    t.hideturtle()
    splash()
    screen.bgcolor(SEACOLOUR)
    fish()
    invertedFish()
    bubble()
    t.hideturtle()
## Define Function for Game Mechanics

def game():
    ''' Creates input/output boxes for players to interact and involves gameplay structure'''
    screen.tracer(0)
    t.hideturtle()
    totalDistance = 0
    totalScore = 0
    closestGuess = 1000000000000000000000
    x = screen.numinput("Player 1", "Player 1: Enter the x Coordinate (Between -450 and 450) for your hidden target",minval=-SCREEN_WIDTH//2,maxval=SCREEN_WIDTH//2)
    y = screen.numinput("Player 1", "Player 1: Enter the y Coordinate (Between -225 and 225) for your hidden target",minval=-SCREEN_HEIGHT//2,maxval=SCREEN_HEIGHT//2) # Asks user for x and y values of target
    t2.up()
    t2.goto(x,y-5)
    t2.down()
    t2.fillcolor("Orange")
    t2.begin_fill()
    t2.circle(5)
    t2.end_fill()
    for i in range(5): # Flashes the target yellow and red so player 1 can see the location of the placed target
        t2.begin_fill()
        t2.fillcolor("Yellow")
        t2.circle(5)
        t2.end_fill()
        screen.update()
        time.sleep(0.5)
        t2.begin_fill()
        t2.fillcolor("Red")
        t2.circle(5)
        t2.end_fill()
        screen.update()
        time.sleep(0.5)
        screen.update()
    t2.clear()
    t.hideturtle()
    t2.hideturtle()
    screen.update()
    for guesses in range (1,5): #For loop to allow player to make 4 guesses
        xGuess = screen.numinput(f"Player 2: Guess #{guesses}", "Player 2: Enter the x Coordinate (Between -450 and 450) for your guess",minval=-SCREEN_WIDTH//2,maxval=SCREEN_WIDTH//2)
        yGuess = screen.numinput(f"Player 2: Guess #{guesses}", "Player 2: Enter the y Coordinate (Between -225 and 225) for your guess",minval=-SCREEN_HEIGHT//2,maxval=SCREEN_HEIGHT//2)
        t.up()
        t.goto(xGuess,yGuess)
        for i in range(5): #Creates a blinking effect to show where guess has been placed
            t.goto(xGuess,yGuess-5)
            t.begin_fill()
            t.fillcolor("Black")
            t.circle(5)
            t.end_fill()
            screen.update()
            time.sleep(0.2)
            t.begin_fill()
            t.fillcolor("Green")
            t.circle(5)
            t.end_fill()
            screen.update()
            time.sleep(0.3)
            screen.update()
        distance = math.sqrt((xGuess-x)**2 + (yGuess-y)**2) #Calculates distance between guess and target
        distanceCheck = max(0,200 - distance) #Takes the larger value between 0 and 200-Distance
        score = (distanceCheck**2)/4000 #Calculates score based off of distance
        totalScore = score + totalScore #Uses Accumulator Pattern to Sum Total Score
        t.goto(xGuess - 40, yGuess+10)
        t.write(f"Score: {score:.2f}", align = "left", font = ("Comic Sans MS",9,"bold"))
        t.goto(xGuess - 40, yGuess+20)
        t.write(f"Distance: {distance:.0f} pixels ", align = "left", font = ("Comic Sans MS",9,"bold"))
        closestGuess = min(closestGuess, distance) #Takes the smaller value between closestGuess and distance
        totalDistance = totalDistance + distance #Uses accumulator pattern to add up distances
    t2.up()
    t2.goto(x,y-5)
    t2.down()
    t2.fillcolor("Orange")
    t2.begin_fill()
    t2.circle(5)
    t2.end_fill()
    for i in range(5): # Flashes target location for players to see
        t2.begin_fill()
        t2.fillcolor("Yellow")
        t2.circle(5)
        t2.end_fill()
        screen.update()
        time.sleep(0.5)
        t2.begin_fill()
        t2.fillcolor("Red")
        t2.circle(5)
        t2.end_fill()
        screen.update()
        time.sleep(0.5)
        screen.update()
    time.sleep(3)
    t.clear()
    t2.clear()
    t.goto(0,0)
    ## Creates game end screen and displays stats
    screen.bgcolor("Orange")
    t.goto(0,100)
    t.write("Hide and SEAk", align = "center", font = ("Comic Sans MS",35, "bold"))
    t.goto(0,60)
    t.write("Game Summary:", align = "center", font = ("Comic Sans MS",20, "bold"))
    t.goto(0,30)
    t.write(f"Total Score: {totalScore:.2f}", align = "center", font = ("Comic Sans MS",13, "bold"))
    t.goto(0,0)
    t.write(f"Total Distance: {totalDistance:.0f}", align = "center", font = ("Comic Sans MS",13, "bold"))
    t.goto(0,-30)
    t.write(f"Closest Guess: {closestGuess:.0f} pixels away", align = "center", font = ("Comic Sans MS",13, "bold"))





t.hideturtle()
t2.hideturtle()
background()
game()
## End of your code

# Make a clean exit
screen.exitonclick()
