import copy
import a_star
from backup import common


############################################################################
def get_best_pair(ship_floor, coordinates, a, dir, type):
   max_dist = 0
   min_dist = float('inf')
   best_coord = None
   x_min, y_min, x_max, y_max = common.get_bounds(ship_floor, dir, a)


   # print(f"for {dir}  ({x_min},{y_min}) - ({x_max},{y_max})")
   if(type == "LONGEST"):
       for coordinate in coordinates:
           if(coordinate[0] >= x_min and coordinate[0] < x_max and coordinate[1] >= y_min and coordinate[1] < y_max):
               dist = abs(a[0] - coordinate[0]) + abs(a[1] - coordinate[1])
               if dist >= max_dist:
                   max_dist = dist
                   best_coord = coordinate
   else:
       for coordinate in coordinates:
           if(coordinate[0] >= x_min and coordinate[0] < x_max and coordinate[1] >= y_min and coordinate[1] < y_max):
               dist = abs(a[0] - coordinate[0]) + abs(a[1] - coordinate[1])
               if dist < min_dist:
                   min_dist = dist
                   best_coord = coordinate
   return best_coord
################################################
def find_better_target(open_cells, target, dirs):
   for dir in dirs:
       if(target in dir):
           return target
       else:
           for dx, dy in common.directions:
               nx = target[0] + dx
               ny = target[1] + dy
               if (nx, ny) in open_cells and (nx, ny) in dir:
                   return (nx, ny)
################################################
def run (ship_floor):
   target = None
   open_cells = common.get_open_positions(ship_floor, target)
   rights, lefts, ups, downs, one_dirs, two_dirs, three_dirs, four_dirs = common.get_possible_move_matrix(ship_floor)
   dead_cells = copy.deepcopy(one_dirs)
   # print(f"dead cells : {dead_cells}")
   target = common.median_cell(open_cells)
   # print(f"median cell: {target}")
   target = find_better_target(open_cells, target, [four_dirs, three_dirs, two_dirs, one_dirs])
   # print(f"new target : {target}")
   total_move = 0
   count = 0
   next_dir = ["TL", "TR", "BR", "BL"]
   while (True):
       dir = next_dir[(count % 4)]
       if (len(open_cells) < 1):
           # print("No more cells to merge")
           break
       if(len(dead_cells) < 1):
           start = get_best_pair(ship_floor, open_cells, target, dir, "LONGEST")
       else:
           start = get_best_pair(ship_floor, dead_cells, target, dir, "LONGEST")
           # print(f"dir = {dir} start={start}")
       if start:
           if start != target:
               moves = a_star.a_star_moves(ship_floor, start, target)
               # print(f" finding moves for start={start}, end={target}, moves={moves}")
               total_move = total_move + len(moves)
               # print(f"dir:{dir}, start: {start}, target: {target}, moves: {moves}")
               for move in moves:
                   common.move_to_direction(ship_floor, move, target)
               open_cells = common.get_open_positions(ship_floor, target)
               dead_cells = common.evaluate_dead_cells(ship_floor, dead_cells)
       count = count + 1
   return target, total_move, count


######## main ########
# max_size = 5
# print("### MAIN ######")
# # ship_floor = generate_ship.create_ship(max_size, max_size)
# ship_floor = [
# [1, 1, 1, 0, 1],
# [1, 1, 1, 1, 1],
# [1, 1, 1, 1, 0],
# [1, 0, 0, 1, 0],
# [1, 1, 0, 1, 1]
#     ]
# common.print_array(ship_floor)
# target, moves, iterations = run(ship_floor)
# print(f"total moves : {moves}, target : {target}, iterations: {iterations}")
# print("### FINAL ######")
# common.print_array(ship_floor)
