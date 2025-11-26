import heapq
from collections import deque
from datetime import datetime

import generate_ship
import cowans
import a_star

directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]  # up, down, left, right
############################################################################
def print_array(ship_floor):
    for row in ship_floor:
        print(row)
############################################################################
def is_dead_end(ship_floor, x, y):
   max_rows = len(ship_floor)
   max_cols = len(ship_floor[0])
   neighbors = 0
   for dx, dy in directions:
       nx, ny = x + dx, y + dy
       if 0 <= nx < max_rows and 0 <= ny < max_cols and ship_floor[nx][ny] != 0:
           neighbors = neighbors + 1
   return neighbors <= 1

############################################################################
def is_merge(ship_floor, x, y, max_rows, max_cols):
   if( 0 <= x < max_rows and 0 <= y < max_cols):
       if( ship_floor[x][y] != 0) :
           return True
   return False

############################################################################
def find_move_chances(ship_floor):
    max_rows = len(ship_floor)
    max_cols = len(ship_floor[0])
    left = 0
    right = 0
    up = 0
    down = 0
    row_size = len(ship_floor)
    col_size = len(ship_floor[0])
    for row in range(row_size):
        for col in range(col_size):
            for dx, dy in directions:
                if((dx, dy) == (-1, 0) and ship_floor[row][col] != 0 and is_merge(ship_floor, row + dx, col + dy, max_rows, max_cols)):
                    if (ship_floor[row][col] > 0):
                        if (ship_floor[row+dx][col+dy] > 0):
                            up = up + 1
                        if(is_dead_end(ship_floor, row + dx, col + dy)):
                            up = up - 2
                        if (is_dead_end(ship_floor, row, col)):
                            up = up + 2
                elif((dx, dy) == (1, 0) and ship_floor[row][col] != 0 and is_merge(ship_floor, row + dx, col + dy, max_rows, max_cols)):
                    if (ship_floor[row][col] > 0):
                        if (ship_floor[row+dx][col+dy] > 0):
                            down = down + 1
                        if (is_dead_end(ship_floor, row + dx, col + dy)):
                            down = down - 2
                        if (is_dead_end(ship_floor, row, col)):
                            down = down + 2
                elif((dx, dy) == (0, 1) and ship_floor[row][col] != 0 and is_merge(ship_floor, row + dx, col + dy, max_rows, max_cols)):
                    if (ship_floor[row][col] > 0):
                        if (ship_floor[row+dx][col+dy] > 0):
                            right = right + 1
                        if (is_dead_end(ship_floor, row + dx, col + dy)):
                            right = right - 2
                        if (is_dead_end(ship_floor, row, col)):
                            right = right + 2
                elif((dx, dy) == (0, -1) and ship_floor[row][col] != 0 and is_merge(ship_floor, row + dx, col + dy, max_rows, max_cols)):
                    if (ship_floor[row][col] > 0):
                        if (ship_floor[row+dx][col+dy] > 0):
                            left = left + 1
                        if (is_dead_end(ship_floor, row + dx, col + dy)):
                            left = left - 2
                        if (is_dead_end(ship_floor, row, col)):
                            left = left + 2
    #         print(f"({row}, {col})element:{ship_floor[row][col]} up={up}, down={down}, left={left}, right={right}")
    # print(f"{left}, {right}, {up}, {down}")
    return left, right, up, down
############################################################################
def get_corner_cells(open_cells, size):
    least_dist_rb = 2 * size
    least_dist_rt = 2 * size
    least_dist_lb = 2 * size
    least_dist_lt = 2 * size

    best_rb = None
    best_lb = None
    best_rt = None
    best_lt = None

    for x in open_cells:
        dist_rb = abs((size-1) - x[0]) + abs((size-1) - x[1])
        dist_lb = abs((size-1) - x[0]) + abs(0 - x[1])
        dist_lt = abs(0 - x[0]) + abs(0 - x[1])
        dist_rt = abs(0 - x[0]) + abs((size - 1) - x[1])

        if(dist_rb <= least_dist_rb):
            best_rb = x
            least_dist_rb = dist_rb
        if (dist_rt <= least_dist_rt):
            best_rt = x
            least_dist_rt = dist_rt
        if (dist_lb <= least_dist_lb):
            best_lb = x
            least_dist_lb = dist_lb
        if (dist_lt <= least_dist_lt):
            best_lt = x
            least_dist_lt = dist_lt

    return [best_rb, best_rt, best_lb, best_lt]

############################################################################
def bfs_total_distance(ship_floor, start):
    size = len(ship_floor)
    visited = [[False] * size for _ in range(size)]
    queue = deque([(start[0], start[1], 0)])
    visited[start[0]][start[1]] = True
    total = 0
    while queue:
        x, y, dist = queue.popleft()
        total += dist
        for dx, dy in directions:
            nx, ny = x + dx, y + dy
            if 0 <= nx < size and 0 <= ny < size and ship_floor[nx][ny] >= 1 and not visited[nx][ny]:
                visited[nx][ny] = True
                queue.append((nx, ny, dist + 1))
    return total
############################################################################
def find_best_target(ship_floor, possible_cells):
    max_distance = float("inf")
    best_corner = None
    for x in possible_cells:
        if(x != None):
            current_distance = bfs_total_distance(ship_floor, x)
            if(current_distance <= max_distance):
                max_distance = current_distance
                best_corner = x
    return best_corner
############################################################################
def find_best_move(move_directions, last):
   if( move_directions[0] + move_directions[1] + move_directions[2] + move_directions[3] <= 0):
       return None
   heap = []
   for (y, z) in [(move_directions[0], "left"),  (move_directions[1], "right"), (move_directions[2], "up"), (move_directions[3], "down")]:
       if(last == "left" and z == "right"):
           continue
       if (last == "right" and z == "left"):
           continue
       if (last == "up" and z == "down"):
           continue
       if (last == "down" and z == "up"):
           continue
       else:
           heapq.heappush(heap, (-y, z))
   (y, z) = heapq.heappop(heap)
   if( y >= 0):
       return None
   return z
############################################################################
def get_farthest_pair(coordinates, a):
    max_dist = 0
    farthest_pair = None
    for i in range(len(coordinates)):
        dist = abs(a[0] - coordinates[i][0]) + abs(a[1] - coordinates[i][1])
        if dist >= max_dist:
            max_dist = dist
            farthest_pair = (a, coordinates[i])
    return farthest_pair
############################################################################
#### main #####
def run (ship_floor):
    last = None
    move_directions_set = set()
    moves = []
    start_time = datetime.now()
    dead_cells = generate_ship.detect_dead_cells(ship_floor)
    while True:
        move_directions = find_move_chances(ship_floor)
        if(move_directions in move_directions_set):
            # print(f"exiting on loop condition:{move_directions}")
            break
        move_directions_set.add(move_directions)
        last = find_best_move(move_directions, last)
        # print(f"Move directions= {move_directions} Last move: {last}")
        if (last == "left"):
            cowans.move_left(ship_floor, (-1, -1))
            moves.append((0, -1))
        elif (last == "right"):
            cowans.move_right(ship_floor, (-1, -1))
            moves.append((0, 1))
        elif (last == "up"):
            cowans.move_up(ship_floor, (-1, -1))
            moves.append((-1, 0))
        elif (last == "down"):
            cowans.move_down(ship_floor, (-1, -1))
            moves.append((1, 0))
        else:
            # print(f"breaking {move_directions}")
            break
        # print("###################")
        # generate_ship.print_array(ship_floor)

    # print(f"printing moves after initial merge: {len(moves)}")
    # generate_ship.print_array(ship_floor)
    open_cells = cowans.get_open_positions(ship_floor, None)

    if dead_cells:
        # print(f"printing dead cells after initial merge: {dead_cells}")
        target = find_best_target(ship_floor, dead_cells)
    else:
        corner_cells = get_corner_cells(open_cells, len(ship_floor))
        # print(f"printing corner cells after initial merge: {corner_cells}")
        target = find_best_target(ship_floor, corner_cells)

    while (len(open_cells) > 1):
        # print(f"open_cells: {open_cells}")
        (target, start) = get_farthest_pair(open_cells, target)
        moves2 = a_star.a_star_moves(ship_floor, start, target)
        # print(f" A* STAR moves: {moves2} for start={start} end={target}")
        for move in moves2:
            if (move == (0, -1)):
                cowans.move_left(ship_floor, target)
            elif (move == (0, 1)):
                cowans.move_right(ship_floor, target)
            elif (move == (-1, 0)):
                cowans.move_up(ship_floor, target)
            elif (move == (1, 0)):
                cowans.move_down(ship_floor, target)
        # generate_ship.print_array(ship_floor)
        moves = moves + moves2
        open_cells = cowans.get_open_positions(ship_floor, target)
    end_time = datetime.now()
    time_taken = end_time - start_time
    milliseconds = int(time_taken.total_seconds() * 1000)
    # print(f"total moves: {len(moves)} time taken: {milliseconds}")
    return target, len(moves)

######## main ########
# max_size = 100
# print("### MAIN ######")
# ship_floor = generate_ship.create_ship(max_size, max_size)
# generate_ship.print_array(ship_floor)
# moves = run(ship_floor)