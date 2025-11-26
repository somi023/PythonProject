import random
import math

directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]  # left, right, up, down

############################################################################
def print_array(ship_floor):
    for row in ship_floor:
        print(row)
############################################################################
def open_the_cell(x, y, ship_floor):
    ship_floor[x][y] = 1
    blocked_cells_with_1 = get_all_blocked_with_one_open(ship_floor)
    if blocked_cells_with_1:
        return random.choice(blocked_cells_with_1)
    else:
        return (-1, -1)
############################################################################
def how_many_open_neighbor(x, y, ship_floor):
    open_count = 0
    max_rows = len(ship_floor)
    max_cols = len(ship_floor[0])
    if(x-1 >= 0):
        if(ship_floor[x-1][y] == 1):
            open_count = open_count + 1
    if(x+1 < max_rows):
        if(ship_floor[x+1][y] == 1):
             open_count = open_count + 1
    if(y-1 >= 0):
        if(ship_floor[x][y-1] == 1):
            open_count = open_count + 1
    if(y+1 < max_cols):
        if(ship_floor[x][y+1] == 1):
             open_count = open_count + 1
    return open_count
############################################################################
def get_all_blocked_with_one_open(ship_floor):
    max_rows = len(ship_floor)
    max_cols = len(ship_floor[0])
    blocked_cells = []
    for row in range(max_rows):
        for col in range(max_cols):
            if(ship_floor[row][col] == 0):
                neighbor_count = how_many_open_neighbor(row, col, ship_floor)
                if(neighbor_count == 1):
                    blocked_cells.append((row, col))
    return blocked_cells
############################################################################
def detect_dead_cells(ship_floor):
    max_rows = len(ship_floor)
    max_cols = len(ship_floor[0])
    dead_cells = []
    for row in range(max_rows):
        for col in range(max_cols):
            if ship_floor[row][col] == 1:
                open_neighbor_count = 0
                if row  < max_rows -1:
                    if ship_floor[row+1][col] == 1:
                        open_neighbor_count = open_neighbor_count + 1
                if row > 0:
                    if ship_floor[row-1][col] == 1:
                        open_neighbor_count = open_neighbor_count + 1
                if col  < max_cols - 1:
                    if ship_floor[row][col+1] == 1:
                        open_neighbor_count = open_neighbor_count + 1
                if col > 0:
                    if ship_floor[row][col-1] == 1:
                        open_neighbor_count = open_neighbor_count + 1

                if open_neighbor_count == 1:
                    dead_cells.append((row, col))
    return dead_cells
############################################################################
def get_blocked_neighbor(x, y, ship_floor):
    max_rows = len(ship_floor)
    max_cols = len(ship_floor[0])
    neighbors = []
    if(x-1 >= 0):
        if(ship_floor[x-1][y]) == 0:
            neighbors.append((x-1, y))
    if(x+1 < max_rows):
        if(ship_floor[x+1][y] == 0):
             neighbors.append((x+1, y))
    if(y-1 >= 0):
        if(ship_floor[x][y-1] == 0):
            neighbors.append((x, y-1))
    if(y+1 < max_cols):
        if(ship_floor[x][y+1] == 0):
             neighbors.append((x, y+1))
    if neighbors:
        return random.choice(neighbors)
    else:
        return (-1, -1)
############################################################################
def create_ship(max_rows, max_cols):
    ship_floor = [[0 for _ in range(max_rows)] for _ in range(max_cols)]

    row = random.randint(1, max_rows - 2)
    col = random.randint(1, max_cols - 2)

    ship_floor[row][col] = 1
    new_tuple = (row, col)

    while new_tuple[0] != -1 and new_tuple[1] != -1:
        # print(f"opening {new_tuple[0]},{new_tuple[1]}")
        new_tuple = open_the_cell(new_tuple[0], new_tuple[1], ship_floor)

    # print("#########After primary opening##########")
    # print_array(ship_floor)
    dcs = detect_dead_cells(ship_floor)
    # print("######### printing dead cells ##########")
    # print(dcs)
    dc_count = len(dcs)
    current_count = 0
    if dc_count > 0:
        while current_count < math.floor(dc_count / 2):
            dc = dcs[current_count]
            bn = get_blocked_neighbor(dc[0], dc[1], ship_floor)
            if (bn[0] != -1 and bn[1] != -1):
                # print(f"for current count {current_count}: dead cell {dc[0]}, {dc[1]} opening {bn[0]}, {bn[1]}")
                ship_floor[bn[0]][bn[1]] = 1
            current_count = current_count + 1
    else:
        print("no dead cells found")

    # print("#########After secondary opening##########")
    # print_array(ship_floor)
    # dcs = detect_dead_cells(ship_floor)
    # print("######### re-checking dead cells ##########")
    # print(dcs)
    return ship_floor
############################################################################
###### main #############
size = 25
ship_floor = create_ship(size, size)