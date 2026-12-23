#This is a basic implementation plan for the board representation and it's underlying logic 



rows = 20 # number of rows 
columns = 10 # number of columns 

board = [["0" for i in range(columns)] for j in range(rows)]

for row in board:
    print("".join(row))