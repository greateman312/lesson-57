theBoard={'7':' ','8':' ','9':' '
'4':' ','5':' ','6':' '
'1':' ','2':' ','3':' '}

board_keys=[]
for  key in theBoard:

def printBoard(board):
print(board['7']+'I'+board['8']+'I'+board['9'])
print('-+-+-')
print(board['4']+'I'+board['5']+'I'+ board['6'])
print('-+-+-')
 print(board['1']+'I'+board['2']+'I'+board['3'])
print('-+-+-')


turn='X'
count=0
for i in range(10):
printBoard(theBoard)
print("it`s your turn,"+turn".Move to which place?") 
move=input()

if theBoard[move]==' ':
 theBoard[move]=turn
 count+= 1
else:
 print("that placeis already filled.\nMove to which place?")continue