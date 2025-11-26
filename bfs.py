import collections
import generate_ship

directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]  # up, down, left, right

def print_array(ship_floor):
    for row in ship_floor:
        print(row)
def print_move_list(moveList):
    for row in moveList:
        print(row)

def is_valid(ship_floor, x, y, max_rows, max_cols):
    if( 0 <= x < max_rows and 0 <= y < max_cols):
        if( ship_floor[x][y] != 0) :
            return True
    return False

def get_unblocked_cells(ship_floor):
    cells = []
    max_rows = len(ship_floor)
    max_cols = len(ship_floor[0])
    for r in range(max_rows):
        for c in range(max_cols):
            if ship_floor[r][c] != 0:
                cells.append((r,c))
    return cells

############################################################################

def bfs(ship_floor, start):
    D = len(ship_floor)
    visited = [[False] * D for _ in range(D)]
    distance = [[float('inf')] * D for _ in range(D)]
    queue = collections.deque()

    sx, sy = start
    queue.append((sx, sy, 0))
    visited[sx][sy] = True
    distance[sx][sy] = 0

    while queue:
        x, y, dist = queue.popleft()
        for dx, dy in directions:
            nx, ny = x + dx, y + dy
            if (
                0 <= nx < D and 0 <= ny < D and
                not visited[nx][ny] and
                ship_floor[nx][ny] == 1
            ):
                visited[nx][ny] = True
                distance[nx][ny] = dist + 1
                queue.append((nx, ny, dist + 1))

    return distance


def find_best_target(ship_floor):
    D = len(ship_floor)
    unblocked_cells = [(i, j) for i in range(D) for j in range(D) if ship_floor[i][j] == 1]
    min_total_distance = float('inf')
    best_target = None

    for target in unblocked_cells:
        dist_matrix = bfs(ship_floor, target)
        total_distance = sum(dist_matrix[i][j] for i, j in unblocked_cells if dist_matrix[i][j] != float('inf'))
        if total_distance < min_total_distance:
            min_total_distance = total_distance
            best_target = target

    return best_target, min_total_distance

def reverse_bfs(ship_floor, target):
    D = len(ship_floor)
    move_map = {}  # maps cell to next move toward target
    visited = [[False] * D for _ in range(D)]
    queue = collections.deque()

    tx, ty = target
    queue.append((tx, ty))
    visited[tx][ty] = True

    while queue:
        x, y = queue.popleft()
        for dx, dy in directions:
            nx, ny = x + dx, y + dy
            if (
                0 <= nx < D and 0 <= ny < D and
                not visited[nx][ny] and
                ship_floor[nx][ny] == 1  # 1 means unblocked
            ):
                visited[nx][ny] = True
                queue.append((nx, ny))
                move_map[(nx, ny)] = (-dx, -dy)  # reverse direction to move toward target

    return move_map
#################@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@

def run(ship_floor):
    unblocked_cells = get_unblocked_cells(ship_floor)
    # print("unblocked_cells")
    # print(unblocked_cells)

    best_cell, total_dist = find_best_target(ship_floor)
    # print(f"best cell: {best_cell}")
    # print(f"total dist: {total_dist}")

    move_map = reverse_bfs(ship_floor, best_cell)
    # print(f"total moves {len(move_map)}")
    # print(move_map)
    return best_cell, len(move_map)

################## main ########################
#
# ship_floor = [
# [1, 1, 1, 1, 1, 0, 1, 1, 1, 1, 1, 1, 1, 0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
# [1, 1, 1, 0, 1, 1, 1, 1, 1, 1, 1, 0, 1, 1, 0, 1, 1, 0, 1, 1, 0, 1, 1, 1, 1],
# [1, 0, 1, 1, 1, 0, 1, 1, 0, 1, 1, 1, 1, 1, 1, 1, 1, 0, 1, 1, 0, 1, 1, 1, 1],
# [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 1, 1],
# [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 1, 0, 0, 0, 0, 1, 0, 1, 1, 1, 1, 1, 0],
# [1, 1, 1, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 1, 1, 1, 1, 1, 1, 1, 0],
# [1, 1, 1, 0, 1, 1, 1, 1, 0, 1, 1, 0, 1, 1, 1, 1, 0, 1, 1, 1, 0, 1, 1, 1, 1],
# [1, 0, 1, 1, 1, 1, 1, 1, 1, 1, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 1, 1],
# [1, 0, 1, 0, 0, 1, 1, 1, 0, 1, 1, 1, 1, 1, 1, 1, 1, 0, 1, 1, 1, 0, 1, 1, 1],
# [1, 1, 1, 1, 1, 1, 0, 1, 1, 1, 0, 0, 1, 1, 0, 1, 0, 1, 1, 0, 1, 1, 1, 0, 0],
# [1, 1, 1, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 1, 0, 1, 1, 0, 1, 0, 0],
# [0, 1, 1, 0, 1, 1, 1, 0, 1, 1, 1, 1, 1, 1, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0],
# [1, 1, 1, 0, 0, 1, 1, 0, 1, 1, 1, 0, 1, 1, 1, 0, 1, 1, 0, 1, 0, 1, 0, 0, 1],
# [1, 1, 1, 1, 1, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 1, 0, 1, 0, 1],
# [0, 1, 0, 1, 0, 1, 1, 1, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 1, 0, 1, 0, 1],
# [1, 0, 1, 0, 1, 1, 0, 1, 1, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 1, 0, 1],
# [1, 1, 1, 1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0, 1, 1, 0, 1, 1, 0, 1, 0, 1],
# [0, 0, 1, 0, 0, 1, 0, 1, 1, 1, 1, 1, 0, 1, 1, 1, 0, 0, 1, 1, 0, 1, 1, 0, 1],
# [1, 1, 1, 1, 1, 1, 1, 0, 1, 0, 1, 0, 1, 1, 0, 0, 1, 1, 1, 0, 1, 0, 1, 0, 1],
# [1, 0, 1, 0, 1, 0, 1, 1, 1, 0, 0, 0, 1, 0, 1, 1, 0, 1, 0, 1, 1, 1, 1, 1, 1],
# [1, 1, 0, 1, 1, 0, 1, 0, 1, 1, 1, 1, 1, 1, 0, 1, 1, 1, 0, 1, 0, 1, 0, 0, 1],
# [0, 0, 0, 1, 0, 1, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 0, 1, 1, 1, 0],
# [1, 1, 1, 1, 0, 1, 0, 1, 1, 0, 1, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 1, 1],
# [1, 0, 0, 1, 1, 0, 1, 0, 1, 0, 0, 0, 1, 0, 0, 1, 0, 1, 0, 1, 0, 1, 1, 0, 1],
# [0, 1, 1, 1, 0, 1, 1, 1, 1, 1, 1, 1, 0, 1, 1, 1, 0, 1, 0, 1, 0, 1, 0, 1, 1]
#     ]
#
# run(ship_floor)
