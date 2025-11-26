import random

directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]  # up, down, left, right
############################################################################
def print_array(ship_floor):
    for row in ship_floor:
        print(row)
############################################################################
def is_dead_end(x, y, ship_floor):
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
    return (open_count == 1)
############################################################################
def is_valid(x, y, max_x, max_y):
    return (x >= 0 and x < max_x and y >= 0 and y < max_y)
############################################################################
def remove_non_dead(ship_floor, blocked_set):
    items_to_remove = []
    for item in blocked_set:
        if(ship_floor[item[0]][item[1]] == 0 and is_dead_end(item[0], item[1], ship_floor)):
            continue
        else:
            items_to_remove.append(item)
    for item in items_to_remove:
        blocked_set.discard(item)
############################################################################
def open_the_cell(x, y, ship_floor):
    max_x = len(ship_floor)
    max_y = len(ship_floor[0])
    blocked_set = set()
    while True:
        ship_floor[x][y] = 1
        remove_non_dead(ship_floor, blocked_set)
        # print(f"opening {x},{y}")
        for (dx, dy) in directions:
            if(is_valid(x + dx, y + dy, max_x, max_y)):
                if(ship_floor[x + dx][y + dy] == 0 and is_dead_end(x + dx, y + dy, ship_floor)):
                    blocked_set.add((x+dx, y+dy))
        if len(blocked_set) > 0:
            x, y = random.choice(list(blocked_set))
            blocked_set.remove((x,y))
        else:
            break
############################################################################
def detect_dead_cells(ship_floor):
    max_x = len(ship_floor)
    max_y = len(ship_floor[0])
    dead_cells = []
    for x in range(max_x):
        for y in range(max_y):
            if ship_floor[x][y] == 1 and is_dead_end(x , y, ship_floor):
                dead_cells.append((x, y))
    return dead_cells
############################################################################
def get_blocked_neighbor(x, y, ship_floor):
    blocked_neighbors = []
    max_x = len(ship_floor)
    max_y = len(ship_floor[0])
    for (dx, dy) in directions:
        if (is_valid(x + dx, y + dy, max_x, max_y)):
            if (ship_floor[x + dx][y + dy ] == 0):
                blocked_neighbors.append((x + dx, y + dy))
    if blocked_neighbors:
        return random.choice(blocked_neighbors)
    else:
        return None
############################################################################
def create_ship(max_rows, max_cols):
    ship_floor = [[0 for _ in range(max_rows)] for _ in range(max_cols)]
    middle_row = max_rows//2
    middle_col = max_cols//2

    ship_floor[middle_row][middle_col] = 1
    open_the_cell(middle_col, middle_col, ship_floor)

    # print("#########After primary opening##########")
    # print_array(ship_floor)
    dcs = detect_dead_cells(ship_floor)
    # print("######### printing dead cells ##########")
    # print(dcs)
    dc_count = len(dcs)
    current_count = 0
    if dc_count > 0:
        while current_count < (dc_count // 2):
            dc = dcs[current_count]
            # print(f"get blocked neighbor for dc={dc}")
            bn = get_blocked_neighbor(dc[0], dc[1], ship_floor)
            if bn:
                # print(f"for current count {current_count}: dead cell {dc[0]}, {dc[1]} opening {bn[0]}, {bn[1]}")
                ship_floor[bn[0]][bn[1]] = 1
                current_count = current_count + 1
            else:
                # print("no dead cells found")
                break

    # print("#########After secondary opening##########")
    # print_array(ship_floor)
    # dcs = detect_dead_cells(ship_floor)
    # print("######### re-checking dead cells ##########")
    # print(dcs)
    return ship_floor
############################################################################
###### main #############
# size = 10
# ship_floor = create_ship(size, size)