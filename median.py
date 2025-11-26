def min_total_moves(grid):
    D = len(grid)
    points = []

    # Step 1: Collect coordinates of all unblocked cells
    for i in range(D):
        for j in range(D):
            if grid[i][j] == 1:
                points.append((i, j))

    if not points:
        return 0, None  # No unblocked cells

    # Step 2: Find median row and column
    rows = sorted([r for r, c in points])
    cols = sorted([c for r, c in points])
    median_row = rows[len(rows) // 2]
    median_col = cols[len(cols) // 2]
    target = (median_row, median_col)

    # Step 3: If target is blocked, search nearby unblocked cell with lowest cost
    def total_cost(center):
        return sum(abs(r - center[0]) + abs(c - center[1]) for r, c in points)

    if grid[median_row][median_col] == 1:
        return total_cost(target), target
    else:
        # Search all unblocked cells for lowest cost
        min_cost = float('inf')
        best_target = None
        for r, c in points:
            cost = total_cost((r, c))
            if cost < min_cost:
                min_cost = cost
                best_target = (r, c)
        return min_cost, best_target

# Example usage
grid = [
    [1, 1, 1, 1],
    [1, 0, 1, 1],
    [1, 1, 0, 1],
    [0, 1, 1, 1]
]

cost, target = min_total_moves(grid)
print(f"Minimum total moves: {cost}")
print(f"Optimal gathering point: ({target[0]+1},{target[1]+1})")  # 1-based indexing
