import heapq

def a_star_moves(grid, start, goal):
    rows, cols = len(grid), len(grid[0])
    directions = [(-1,0), (1,0), (0,-1), (0,1)]  # up, down, left, right

    def is_valid(x, y):
        return 0 <= x < rows and 0 <= y < cols and grid[x][y] != 0

    def heuristic(a, b):
        return abs(a[0] - b[0]) + abs(a[1] - b[1])  # Manhattan distance

    heap = [(heuristic(start, goal), 0, start, [start], [])]
    visited = set()

    while heap:
        f, g, current, path, move = heapq.heappop(heap)
        if current == goal:
            return move

        if current in visited:
            continue
        visited.add(current)

        for dx, dy in directions:
            nx, ny = current[0] + dx, current[1] + dy
            neighbor = (nx, ny)
            if is_valid(nx, ny) and neighbor not in visited:
                new_g = g + 1
                new_f = new_g + heuristic(neighbor, goal)
                heapq.heappush(heap, (new_f, new_g, neighbor, path + [neighbor], move + [(dx, dy)]))

    return None  # No path found

######### main #############
# grid = [
#     [1, 1, 1],
#     [1, 0, 1],
#     [1, 1, 1]
# ]
#
# start = (0, 0)
# goal = (2, 2)
#
# moves = a_star_moves(grid, start, goal)
# print("moves:", moves)
