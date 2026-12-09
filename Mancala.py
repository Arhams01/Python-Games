'''
Arham Siddiqui
400682644
Sidda78

This is a game showcasing mancala

A .txt file with a valid mancala board is required.

'''

def import_board(filename):
    '''
    Takes the filename as a parameter, takes each number in the file line by line and then converts it into a list of integers and returns this list of integers. Additionally checks if there is an odd number of integers, negative entries, a board less than 4 in length and if there are any non-integer entries and returns false if any of these conditions are true.
    '''
    file = open(filename)
    numbers = []
    for line in file:
        if line.strip().isdigit() and int(line) >=0:
            numbers.append(int(line))
        else:
            return False
    if len(numbers) % 2 != 0 or len(numbers) < 4:
        return False

    return numbers


def show_board(board):
    '''
    Takes the board list as a parameter then prints the board into the shell with proper mancala board style formatting, does not return any values.
    '''
    middle = len(board) // 2
    width = len(board) - 2
    indent = width * " "
    for i in range(1,middle):
        print(f" {board[i]}", end = "" )
    print()
    print(f"{board[0]}{indent}{board[middle]}")
    for i in range(len(board)-1,middle,-1):
        print(f" {board[i]}", end = "")
    print()

def score(board):
    '''
    Takes the board list as a parameter then calculates the games current score by summing the number of stones in each players own wells and store then returns player 1's score followed by player 2's(Player 1 is the upper part of board, player 2 is lower part of board).
    '''
    count1 = 0
    count2 = 0
    for i in range(0,len(board)//2):
        count1 += board[i]
    for j in range(len(board)//2, len(board)):
        count2 += board[j]
    return count1,count2

def move(board,index):
    '''
    Takes the board list and index as parameters.
    Checks if index input is invalid --> If invalid returns the original board followed by -1
    Checks which player is playing then performs correct move and modifies board list as needed
    Returns modified board as a list followed by 1 if the player can make another move or 0 if the player cannot make another move.
    '''
    ## Checks for invalid entry in 'index'
    if index == 0 or index == len(board) // 2 or board[index] == 0:
        return board,-1

    ##Player 1
    elif index < len(board) // 2:
        own_store = 0
        opponents_store = len(board) // 2
        stones = board[index]
        board[index] = 0
        position = index
        while stones > 0:
            position -= 1
            if position == opponents_store:
                position -= 1
            if position < 0:
                position = len(board) - 1
            stones -= 1
            board[position] += 1
        if position == own_store:
            return board,1
        elif board[position] == 1 and 0 < position < opponents_store:
            opposite = len(board) - position
            board[own_store] += board[opposite]
            board[opposite] = 0
    ##Player 2
    elif index > len(board) // 2:
        own_store = len(board) // 2
        opponents_store = 0
        stones = board[index]
        board[index] = 0
        position = index
        while stones > 0:
            position -= 1
            if position == opponents_store:
                position -= 1
            if position < 0:
                position = len(board) - 1
            stones -= 1
            board[position] += 1
        if position == own_store:
            return board,1
        elif board[position] == 1 and own_store < position < len(board) :
            opposite = len(board) - position
            board[own_store] += board[opposite]
            board[opposite] = 0

    return board, 0

