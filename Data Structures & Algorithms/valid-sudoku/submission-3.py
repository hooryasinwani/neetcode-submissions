class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rows = []
        cols = []
        boxes = []
        for i in range(9):
            rows.append(set())
            cols.append(set())
            boxes.append(set())
        for row in range(9):
            for col in range(9):
                num = board[row][col]
                if num == ".":
                    continue
                box = (row//3) * 3 + col//3

                if num in rows[row] or num in cols[col] or num in boxes[box]:
                    return False
                rows[row].add(num)
                cols[col].add(num)
                boxes[box].add(num)
        return True
                    
