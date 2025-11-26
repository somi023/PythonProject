import heapq

import generate_ship
import cowans
import a_star

directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]  # up, down, left, right

def is_dead_end(ship_floor, x, y):
    max_rows = len(ship_floor)
    max_cols = len(ship_floor[0])

    neighbors = 0
    for dx, dy in directions:
        nx, ny = x + dx, y + dy
        if 0 <= nx < max_rows and 0 <= ny < max_cols and ship_floor[nx][ny] != 0:
            neighbors = neighbors + 1
    return neighbors <= 1

def is_merge(ship_floor, x, y, max_rows, max_cols):
    if( 0 <= x < max_rows and 0 <= y < max_cols):
        if( ship_floor[x][y] > 0) :
            return True
    return False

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
                if((dx, dy) == (-1, 0) and ship_floor[row][col] > 0 and is_merge(ship_floor, row + dx, col + dy, max_rows, max_cols)):
                    up = up  + 1
                    if(is_dead_end(ship_floor, row + dx, col + dy)):
                        # print(f"dead end found at {(row+dx, col+dy)}")
                        up = up - 2
                    if (is_dead_end(ship_floor, row, col)):
                        # print(f"moving from dead end at {(row, col)}")
                        up = up + 2
                elif((dx, dy) == (1, 0) and ship_floor[row][col] > 0 and is_merge(ship_floor, row + dx, col + dy, max_rows, max_cols)):
                    down = down + 1
                    if (is_dead_end(ship_floor, row + dx, col + dy)):
                        # print(f"moving to dead end at {(row + dx, col + dy)}")
                        down = down - 2
                    if (is_dead_end(ship_floor, row, col)):
                        # print(f"moving from dead end at {(row, col)}")
                        down = down + 2
                elif((dx, dy) == (0, 1) and ship_floor[row][col] > 0 and is_merge(ship_floor, row + dx, col + dy, max_rows, max_cols)):
                    right = right + 1
                    if (is_dead_end(ship_floor, row + dx, col + dy)):
                        # print(f"dead end found at {(row + dx, col + dy)}")
                        right = right - 2
                    if (is_dead_end(ship_floor, row, col)):
                        # print(f"moving from dead end at {(row, col)}")
                        right = right + 2
                elif((dx, dy) == (0, -1) and ship_floor[row][col] > 0 and is_merge(ship_floor, row + dx, col + dy, max_rows, max_cols)):
                    left = left + 1
                    if (is_dead_end(ship_floor, row + dx, col + dy)):
                        # print(f"dead end found at {(row + dx, col + dy)}")
                        left = left - 2
                    if (is_dead_end(ship_floor, row, col)):
                        # print(f"moving from dead end at {(row, col)}")
                        left = left + 2
    return left, right, up, down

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
    return z


# def find_best_move(move_directions, last):
#     if (move_directions == (0,0,0,0)):
#         return None
#
#     if(last == None):
#         if(move_directions[0] >= move_directions[1] and move_directions[0] >= move_directions[2] and move_directions[0] >= move_directions[3]):
#             return "left"
#         elif (move_directions[1] >= move_directions[0] and move_directions[1] >= move_directions[2] and move_directions[1] >= move_directions[3]):
#             return "right"
#         elif (move_directions[2] >= move_directions[0] and move_directions[2] >= move_directions[1] and move_directions[2] >= move_directions[3]):
#             return "up"
#         elif (move_directions[3] >= move_directions[0] and move_directions[3] >= move_directions[1] and move_directions[3] >= move_directions[2]):
#             return "down"
#         else:
#             return None
#     elif(last == "left"):
#         if(move_directions[2] == 0 and move_directions[3] == 0):
#             if(move_directions[0] == 0):
#                 return "right"
#             else:
#                 return "left"
#         elif(move_directions[2] >= move_directions[3]):
#             return "up"
#         else:
#             return "down"
#     elif (last == "right"):
#         if (move_directions[2] == 0 and move_directions[3] == 0):
#             if (move_directions[1] == 0):
#                 return "left"
#             else:
#                 return "right"
#         elif (move_directions[2] >= move_directions[3]):
#             return "up"
#         else:
#             return "down"
#     elif (last == "up"):
#         if (move_directions[0] == 0 and move_directions[1] == 0):
#             if (move_directions[2] == 0):
#                 return "down"
#             else:
#                 return "up"
#         elif (move_directions[0] >= move_directions[1]):
#             return "left"
#         else:
#             return "right"
#     elif (last == "down"):
#         if (move_directions[0] == 0 and move_directions[1] == 0):
#             if (move_directions[3] == 0):
#                 return "up"
#             else:
#                 return "down"
#         elif (move_directions[0] >= move_directions[1]):
#             return "left"
#         else:
#             return "right"


def get_farthest_pair(coordinates):
    max_dist = -1
    farthest_pair = None
    for i in range(len(coordinates)):
        for j in range(i + 1, len(coordinates)):
            a, b = coordinates[i], coordinates[j]
            dist = abs(a[0] - b[0]) + abs(a[1] - b[1])
            if dist > max_dist:
                max_dist = dist
                farthest_pair = (a, b)
    return farthest_pair

#### main #####
def run (ship_floor):
    last = None
    moves = []
    merges = float('inf')
    while True:
        move_directions = find_move_chances(ship_floor)
        # if ( sum(move_directions) > merges):
        #     print(f"No more merges: {move_directions}")
        #     break
        # merges = sum(move_directions)
        last = find_best_move(move_directions, last)
        print(f"Move directions= {move_directions} Last move: {last}")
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
            cowans.move_down(ship_floor, (1, -1))
            moves.append((1, 0))
        else:
            print(f"breaking {move_directions}")
            break
        print("###################")
        generate_ship.print_array(ship_floor)

    open_cells = cowans.get_open_positions(ship_floor, None)
    while (len(open_cells) > 1):
        # print(f"open_cells: {open_cells}")
        (a, b) = get_farthest_pair(open_cells)
        moves2 = a_star.a_star_moves(ship_floor, a, b)
        # print(f" A* STAR moves: {moves2} for start={a} end={b}")
        for move in moves2:
            if (move == (0, -1)):
                cowans.move_left(ship_floor, b)
            elif (move == (0, 1)):
                cowans.move_right(ship_floor, b)
            elif (move == (-1, 0)):
                cowans.move_up(ship_floor, b)
            elif (move == (1, 0)):
                cowans.move_down(ship_floor, b)
        # generate_ship.print_array(ship_floor)
        moves = moves + moves2
        open_cells = cowans.get_open_positions(ship_floor, None)
    print(f"total moves: {len(moves)}")

#### main ########
max_size = 30
print("### MAIN ######")
ship_floor = generate_ship.create_ship(max_size, max_size)
generate_ship.print_array(ship_floor)
run(ship_floor)




