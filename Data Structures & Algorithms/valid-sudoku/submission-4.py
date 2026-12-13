class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        #note- by integer dividing by 3, you get to know which box you are in the sodoku
        '''
        mistakes i made- did not use hashmap, used plain sets instead, but we need to index
        notice squares[ (i//3, j//3) ]
        '''

        rows = defaultdict(set)
        cols = defaultdict(set)
        squares = defaultdict(set)

        for i in range(9):
            for j in range(9):

                if board[i][j] == ".":
                    continue

                if board[i][j] in rows[i]:
                    return False
                if board[i][j] in cols[j]:
                    return False
                if board[i][j] in squares[ (i//3, j//3)]:
                    return False
                
                rows[i].add(board[i][j])
                cols[j].add(board[i][j])

                squares[(i//3, j//3)].add(board[i][j])
        
        return True