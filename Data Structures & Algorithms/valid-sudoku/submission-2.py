"""
input: 9 by 9 sudoku board
output: True if sudoku board is valid
        False otherwise 

Q? Is the board full > does not need to be full

- array of sets 1. Rows 2. columns
- Go through entire board
    if number is already in row/colum set
        return False
    add numbers to board

- outer loop goes through n rows
    - set of seen values per row
    - 
row(), col()
[(),(),()]  
[(),(),()] 
[(),(),()] 
"""
class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        n = len(board) 
        blocks = [[set() for i in range(n//3)] for j in range (n // 3)]
        #print(blocks)
        seen_row = [set() for i in range(n)]
        seen_col = [set() for i in range(n)]

        def get_idx(i):
            if 0 <= i < 3:
                return 0
            elif 3 <= i < 6:
                return 1
            
            return 2

        for row in range(n):
            for col in range(n):
                cell = board[row][col]
                if cell == ".":
                    continue

                if (cell in seen_row[row] or cell in seen_col[col]
                    or cell in blocks[get_idx(row)][get_idx(col)]):
                    return False
                
                seen_row[row].add(cell)
                seen_col[col].add(cell)
                blocks[get_idx(row)][get_idx(col)].add(cell)
        
        return True









