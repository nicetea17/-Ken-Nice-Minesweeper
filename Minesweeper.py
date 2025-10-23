import random
import os
global end
end = True
global win 
win = False
#initializing an empty minefield
minefield = [[0, 0, 0, 0, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0, 0, 0, 0], 
            [0, 0, 0, 0, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0, 0, 0, 0]]
def instructions():
    print('To play (ken)Nice minesweeper, please read and follow the instructions below:')
    print('     ~1~ Nice minesweeper involves a minefield full of bombs, flowers and numbers')
    print('     ~2~ You begin with an empty board, just like the one shown below')
    print('     ~3~ Be sure to use a very specific format to reveal or flag a square. Type in the row-corresponding CAPITAL letter followed by the column-corresponding number of the square you wish to reveal/flag. Then press the enter button. [ex. F1 reveals the square at that location]')
    print('     ~4~ Objective is to flag (⚑) all of the mines ; You flag a mine by typing in "!" followed by the corresponding location (~2~) [ex. !D2 flags the square D2])')
    print('     ~5~ The number in each square represents the total number of bombs THAT square is touching, counting all 8 squares around it [ex. 0 means 0 bombs surrounding that square]')
    print('     ~6~ Use the numbers to figure out which of the blank squares have mines and which are safe to reveal. Reveal safe squares by typing the location - Capital Row Letter followed by Column Numbe (~2~) [ex. I2]')
    print('     ~7~ The special flowers in this game, symbolized by "*", are helpers unique to Nice Minesweeper! If you reveal a square with a *, a mine location without an existing flag will automatically be flagged for you')
    print('     ~8~ You lose the whole game if you reveal a square that has a bomb!! (this means your first move could result in a loss) [ex. A8 while A8 has a mine]')
    print('     ~9~ You win the game once all mines have been flagged!!')
    print('     ~10~ Note that the board does not have a set number of bombs or flowers... The board is randomized everytime  ')
    print('')
    print('Start the game by choosing anywhere to reveal!! [ex. A0] These first few are based solely on luck... try not to lose in the first three rounds :))')
    print('')
    
#setting up the minefield with mines, flowers, and numbers
def createField():
    global minesLeft
    minesLeft = 0
    i=0
    while i<9:
        k = random.randrange(0,5)
        if i+1<=8:
            tempBelow = True
        else:
            tempBelow=False
        if i-1>=0:
            tempAbove = True
        else:
            tempAbove=False
        while k>0:
            rand = random.randrange(0,9)
            if minefield[i][rand]!="!":
                minefield[i][rand] = "!" #bomb
                minesLeft+=1
                if rand+1!=9 and minefield[i][rand+1]!="!":
                    minefield[i][rand+1]+=1    
                if rand-1>=0 and minefield[i][rand-1]!="!":
                    minefield[i][rand-1]+=1
                if tempBelow:
                    if minefield[i+1][rand]!="!":
                        minefield[i+1][rand]+=1
                    if rand+1!=9 and minefield[i+1][rand+1]!="!":
                        minefield[i+1][rand+1]+=1    
                    if rand-1>=0 and minefield[i+1][rand-1]!="!":
                        minefield[i+1][rand-1]+=1
                if tempAbove:
                    if minefield[i-1][rand]!="!":
                        minefield[i-1][rand]+=1
                    if rand+1!=9 and minefield[i-1][rand+1]!="!":
                        minefield[i-1][rand+1]+=1   
                    if rand-1>=0 and minefield[i-1][rand-1]!="!":
                        minefield[i-1][rand-1]+=1

            k-=1
        i+=1
    i=0
    while i<3:
        r = random.randrange(0,9)
        c = random.randrange(0,9)
        if minefield[r][c]!="!":
            minefield[r][c] = "*" #flower
        i+=1

#initialize the visible board that is shown to player
vBoard = [[' ', ' ', ' ', ' ', ' ', ' ', ' ', ' ', ' '], [' ', ' ', ' ', ' ', ' ', ' ', ' ', ' ', ' '], [' ', ' ', ' ', ' ', ' ', ' ', ' ', ' ', ' '],
     [' ', ' ', ' ', ' ', ' ', ' ', ' ', ' ', ' '], [' ', ' ', ' ', ' ', ' ', ' ', ' ', ' ', ' '], [' ', ' ', ' ', ' ', ' ', ' ', ' ', ' ', ' '], 
     [' ', ' ', ' ', ' ', ' ', ' ', ' ', ' ', ' '], [' ', ' ', ' ', ' ', ' ', ' ', ' ', ' ', ' '], [' ', ' ', ' ', ' ', ' ', ' ', ' ', ' ', ' ']]
#prints out the board to player
def printVBoard(obj):
    print('    0   1   2   3   4   5   6   7   8')
    print('  -------------------------------------')
    global lst 
    lst = ["A", "B", "C", "D", "E", "F", "G", "H", "I"]
    for r in range (0, 9):
        print(lst[r],'|',obj[r][0],'|',obj[r][1],'|',obj[r][2],'|',obj[r][3],'|',obj[r][4],'|',obj[r][5],'|',obj[r][6],'|',obj[r][7],'|',obj[r][8],'|')
        if not r == 8:
            print('  -------------------------------------')
    print('  -------------------------------------')
#clears the output
def clearOutput():
    os.system("clear")
#gets input from player and determining whether the input flags the location or reveals the square
def playerMove():
    move = input('Reveal a square [ex. A5] or Mark a mine [ex. !B3]')
    if move[0] == '!':
        mark(int(lst.index(move[1])), int(move[2]))
    else:
        reveal(int(lst.index(move[0])), int(move[1]))
#if player chooses to reveal a square, this method will determine whether the player revealed a mine or a safe (numbered) square
def reveal(r,c):
    global end
    global win
    loc = minefield[r][c]
    #if player reveals a bomb, the game ends and player loses the game
    if loc =='!': 
        win = False
        end = False
    #if player reveals a flower, a mine that isn't already flagged is flagged for the player
    elif loc =='*':
        b=False
        vBoard[r][c] = loc
        for row in range(0,8):
            for col in range(0,8):
                if minefield[row][col] =='!' and vBoard[row][col] != '⚑':                     
                     mark(row, col)
                     b=True
                     break
            if b:
                break
        clearOutput()
        printVBoard(vBoard)
    #else the square is safe and revealed to player
    else:
        vBoard[r][c] = loc
        clearOutput()
        printVBoard(vBoard)
#if player chooses to flag a square, this method will determine whether the player flagged a mine or a safe (numbered) square
def mark(r,c):
    global minesLeft
    #if the square is already flagged, it can't be flagged again
    if vBoard[r][c]== '⚑' :
        pass
    #if the square is a non-flagged mine, it is flagged
    elif minefield[r][c]=="!":
        minesLeft-=1
        vBoard[r][c] = '⚑'
        clearOutput()
        printVBoard(vBoard)
    #if the square is safe, the user will get a "Not a mine" message and has to reveal/flag another square to continue
    else:
        print("Not a Mine!")
        playerMove()
#checks after every move if the game has ended
def checkEnd():
    global end
    global win
    if minesLeft == 0 :
        win = True
        end = False
        endGame(win)
    elif end == False:
        endGame(win)
#if the game has ended, this method will clear the output and print the corresponding message win/lose
def endGame(w):
    clearOutput()
    if w:
        print("Congrats!! You won!!")
    else:
        print("You lost! Restart by clicking Run again")

instructions()
createField()
printVBoard(vBoard)
while end:
    playerMove()
    checkEnd()
   # print(minefield)