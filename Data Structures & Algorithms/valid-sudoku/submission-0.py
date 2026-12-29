class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:

        grid = defaultdict(set)
        rows = defaultdict(set)
        columns = defaultdict(set)
        for row in range(9):
            for col in range(9):
                currentBlk = board[row][col]
                if currentBlk == ".":
                    continue
                if currentBlk in rows[row]:
                    return False
                if currentBlk in columns[col]:
                    return False
                if currentBlk in grid[(row // 3, col // 3)]:
                    return False
                    
                columns[col].add(currentBlk)
                rows[row].add(currentBlk)
                grid[(row // 3, col // 3)].add(currentBlk)
        
        return True
                
                
        