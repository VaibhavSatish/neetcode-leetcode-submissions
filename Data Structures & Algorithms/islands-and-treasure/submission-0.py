class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        INF = (2**31)-1
        visited_cells = set()
        queue = deque()
        for r in range(len(grid)):
            for c in range(len(grid[0])):
                if grid[r][c] == 0:
                    queue.append([r,c])
                    visited_cells.add((r,c))
        def addCell(row:int, col:int):
            if row < 0 or col < 0 or row == len(grid) or col == len(grid[0]) or (row,col) in visited_cells or grid[row][col] == -1:
                return
            visited_cells.add((row,col))
            queue.append([row, col])
        distance = 0
        while queue:
            for i in range(len(queue)):
                row,col = queue.popleft()
                grid[row][col] = distance
                addCell(row+1, col)
                addCell(row-1, col)
                addCell(row, col+1)
                addCell(row, col-1)
            distance+=1
    
            