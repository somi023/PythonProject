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
def find_median(nums):
    sorted_lst = sorted(nums)
    size = len(sorted_lst)
    x = size // 2

    if size % 2 == 1:
        return sorted_lst[x]
    else:
        return (sorted_lst[x - 1] + sorted_lst[x]) // 2
############################################################################
def median_cell(ship_floor):
    open_cells = cowans.get_open_positions(ship_floor, None)
    x_list = []
    y_list = []
    for open_cell in open_cells:
        x_list.append(open_cell[0])
        y_list.append(open_cell[1])
    x = find_median(x_list)
    y = find_median(y_list)

    max_dist = float('inf')
    mid_cell = open_cells[0]
    for open_cell in open_cells:
        dist = abs(open_cell[0] - x) + abs(open_cell[1] - y)
        # print(f"dist = {dist} for ({open_cell[0]}, {open_cell[1]})")
        if dist < max_dist:
            max_dist = dist
            mid_cell = open_cell
    # print(f"max_dist = {max_dist}, mid_cell = {mid_cell}")
    return mid_cell
############################################################################
def get_dead_cells(ship_floor):
    max_rows = len(ship_floor)
    max_cols = len(ship_floor[0])
    dead_cells = []
    for x in range(max_rows):
        for y in range(max_cols):
            neighbors = 0
            for dx, dy in directions:
                nx, ny = x + dx, y + dy
                if 0 <= nx < max_rows and 0 <= ny < max_cols and ship_floor[nx][ny] != 0:
                    neighbors = neighbors + 1
            if neighbors == 1:
                dead_cells.append((x,y))
    return dead_cells
############################################################################
def get_farthest_pair(ship_floor, coordinates, a):
    max_dist = 0
    farthest_pair = (None, None)
    for coordinate in coordinates:
        if(ship_floor[coordinate[0]][coordinate[1]] > 0):
            dist = abs(a[0] - coordinate[0]) + abs(a[1] - coordinate[1])
            if dist >= max_dist:
                max_dist = dist
                farthest_pair = (a, coordinate)
    return farthest_pair
############################################################################
def run (ship_floor):
    open_cells = cowans.get_open_positions(ship_floor, None)
    dc = generate_ship.detect_dead_cells(ship_floor)
    # print(f"dead cells : {dc}")
    target = median_cell(ship_floor)
    # print(f"median cell: {target}")
    total_move = 0
    while (True):
        (target, start) = get_farthest_pair(ship_floor, open_cells, target)
        if(start == None or start == target):
            break
        moves = a_star.a_star_moves(ship_floor, start, target)
        total_move = total_move + len(moves)
        # print(f"start: {start}, target: {target}, moves: {moves}")
        for move in moves:
            cowans.move_to_direction(ship_floor, move, target)

    return target, total_move

######## main ########
# max_size = 100
# print("### MAIN ######")
# ship_floor = generate_ship.create_ship(max_size, max_size)
# generate_ship.print_array(ship_floor)
# target, moves = run(ship_floor)
# print(f"total moves : {moves}, target : {target}")
# print("### FINAL ######")
# generate_ship.print_array(ship_floor)