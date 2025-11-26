import random
import heapq
from backup import common
import generate_ship

def print_array(ship_floor):
    for row in ship_floor:
        print(row)

def print_move_list(moveList):
    for row in moveList:
        print(row)

def count_moves(moveList):
    count = 0
    if moveList:
        for row in moveList:
            count += len(row)
    return count
############################################################################
def get_open_positions(ship_floor, target):
    positions = []
    row_size = len(ship_floor)
    col_size = len(ship_floor[0])
    for row in range(row_size):
        for col in range(col_size):
            if ship_floor[row][col] > 0:
                if(target != (row, col)):
                    positions.append((row, col))
    return positions

############################################################################
def is_valid(ship_floor, x, y, max_rows, max_cols):
    if( 0 <= x < max_rows and 0 <= y < max_cols):
        if( ship_floor[x][y] != 0) :
            return True
    return False

#################### manhattan A* distance problem ##########################
def manhattan_distance(start, end):
    return abs(start[0] - end[0]) + abs(start[1] - end[1])
############################################################################
def a_star(ship_floor, start, end):
    max_rows = len(ship_floor)
    max_cols = len(ship_floor[0])
    pathList = []
    moveList = []
    heap = []
    pathList.append(start)

    heapq.heappush(heap, (0 + manhattan_distance(start, end), 0, start, pathList, moveList))  # (f, g, position, path, move)
    visited = set()

    while heap:
        f, g, current, path, moves = heapq.heappop(heap)
        if current == end:
            return moves

        if current in visited:
            continue
        else:
            visited.add(current)

        for d in generate_ship.directions:
            (nx, ny) = current[0] + d[0], current[1] + d[1]
            neighbor = (nx, ny)
            if is_valid(ship_floor, nx, ny, max_rows, max_cols) and neighbor not in visited:
                new_g = g + 1
                new_f = new_g + manhattan_distance(neighbor, end)
                heapq.heappush(heap, (new_f, new_g, neighbor, path + [neighbor], moves + [d]))
    return None
############################################################################
def move_up(ship_floor, target):
    max_rows = len(ship_floor)
    max_cols = len(ship_floor[0])
    for x in range(1, max_rows, 1):
        for y in range(max_cols):
            if ((x, y) == target):
                continue
            current_value = ship_floor[x][y]
            if (current_value > 0):
                new_value = ship_floor[x-1][y]
                if (new_value == 0):
                    # print(f"cant move to position {x-1}, {y}")
                    continue
                elif (new_value == -1):
                    # print(f"moving to empty position {x-1}, {y}")
                    ship_floor[x-1][y] = current_value
                    ship_floor[x][y] = - 1
                else:
                    ship_floor[x-1][y] = current_value + new_value
                    ship_floor[x][y] = - 1
############################################################################
def move_down(ship_floor, target):
    max_rows = len(ship_floor)
    max_cols = len(ship_floor[0])
    for x in range(max_rows - 2, -1, -1):
        for y in range(max_cols):
            if ((x, y) == target):
                continue
            current_value = ship_floor[x][y]
            if (current_value > 0):
                new_value = ship_floor[x+1][y]
                if (new_value == 0):
                    # print(f"cant move to position {x+1}, {y}")
                    continue
                elif (new_value == -1):
                    # print(f"moving to empty position {x+1}, {y}")
                    ship_floor[x+1][y] = current_value
                    ship_floor[x][y] = - 1
                else:
                    ship_floor[x+1][y] = current_value + new_value
                    ship_floor[x][y] = - 1
############################################################################
def move_right(ship_floor, target):
    max_rows = len(ship_floor)
    max_cols = len(ship_floor[0])
    for y in range(max_cols - 2, -1, -1):
        for x in range(max_rows):
            if ((x, y) == target):
                continue
            current_value = ship_floor[x][y]
            if (current_value > 0):
                new_value = ship_floor[x][y + 1]
                if (new_value == 0):
                    # print(f"cant move to position {x}, {y + 1}")
                    continue
                elif (new_value == -1):
                    # print(f"moving to empty position {x}, {y + 1}")
                    ship_floor[x][y + 1] = current_value
                    ship_floor[x][y] = - 1
                else:
                    ship_floor[x][y + 1] = current_value + new_value
                    ship_floor[x][y] = - 1
############################################################################
def move_left(ship_floor, target):
    max_rows = len(ship_floor)
    max_cols = len(ship_floor[0])
    for y in range(1, max_cols, 1):
        for x in range(max_rows):
            if ((x, y) == target):
                continue
            current_value = ship_floor[x][y]
            if (current_value > 0):
                new_value = ship_floor[x][y - 1]
                if (new_value == 0):
                    # print(f"cant move to position {x}, {y - 1}")
                    continue
                elif (new_value == -1):
                    # print(f"moving to empty position {x}, {y - 1}")
                    ship_floor[x][y - 1] = current_value
                    ship_floor[x][y] = - 1
                else:
                    ship_floor[x][y - 1] = current_value + new_value
                    ship_floor[x][y] = - 1
######################## main#####################################
def move_to_direction(ship_floor, move, target):
    if (move == (0, -1)):
        move_left(ship_floor, target)
    elif (move == (0, 1)):
        move_right(ship_floor, target)
    elif (move == (-1, 0)):
        move_up(ship_floor, target)
    elif (move == (1, 0)):
        move_down(ship_floor, target)


def run(ship_floor):
    ###### recalculate  the dead cells
    dcs = generate_ship.detect_dead_cells(ship_floor)
    # print(f"after reopening dead cells are {dcs}")
    # print_array(ship_floor)
    target = random.choice(dcs)
    ###### Dr Cowans strategy ########
    moveList = []
    if target:
        op = get_open_positions(ship_floor, target)
        open_count = len(op)
        while (open_count > 0):
            start = random.choice(op)
            # print(f"The start is {start} and target is {target}")
            moves = a_star(ship_floor, start, target)
            moveList.append(moves)
            # print_array(ship_floor)
            # print(f"The manhattan path moves is: {moves}")
            for move in moves:
                move_to_direction(ship_floor, move, target)
                # print(f"after this move {move} :")

            # print_array(ship_floor)
            op = get_open_positions(ship_floor, target)
            open_count = len(op)
            # print(f"after all moves, with open count {open_count}")

    ############### final result ####################
    print("after completing the strategy")
    print_array(ship_floor)
    print("List of moves")
    print_move_list(moveList)
    print(f"Total moves: {count_moves(moveList)}")
    return target, count_moves(moveList)

###### main ###########
max_rows = 5
ship_floor = generate_ship.create_ship(max_rows, max_rows)
common.print_array(ship_floor)
run(ship_floor)

