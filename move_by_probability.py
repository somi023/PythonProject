import random

import a_star
import common
import generate_ship


############################################################################

def run(ship_floor, alpha, locator, target, original_bot):
   move_list = []
   (rights, lefts, ups, downs, one_dirs, two_dirs, three_dirs, four_dirs,
    blocked_cells, open_cells) = common.get_map(ship_floor)

   d_matrix = common.get_distance_matrix(ship_floor, locator)
   bot = original_bot
   cells_to_inspect = open_cells

   iterations = 0
   prev_avg = 0
   prev_cell_location_count = len(open_cells)
   senses_count = 0

   while True:
       if locator == bot:
           # print(f'Bot {bot} reached the locator: {locator} while coalescing')
           break

       probable_moves = common.get_possible_dirs(cells_to_inspect, rights, lefts, ups, downs)
       move_tuple = common.find_best_move_by_probability(
           ship_floor, open_cells, probable_moves, target, alpha, d_matrix
       )
       if move_tuple is None:
           break


       is_beeping = common.sense_beep(bot, alpha, d_matrix)
       senses_count += 1
       iterations += 1


       if is_beeping:
           current_move = move_tuple[0][0]
           current_avg = move_tuple[0][1]
       else:
           current_move = move_tuple[1][0]
           current_avg = move_tuple[1][2]


       common.move_to_direction(ship_floor, current_move, target)
       bot = common.move_bot(ship_floor, current_move, bot)
       move_list.append((is_beeping, current_move, current_avg))

       cells_to_inspect = common.get_cells_to_inspect(ship_floor, open_cells, {target, locator})

       if prev_cell_location_count > len(cells_to_inspect):
           prev_cell_location_count = len(cells_to_inspect)
       else:
           if current_avg > prev_avg:
               prev_avg = current_avg
           else:
               break
   # print(f'after coalescing original bot:{original_bot}, bot:{bot}, target:{target}, locator:{locator}, move_list:{move_list}')
   # common.print_array(ship_floor)
   # start identifying individual cells and move them towards the target
   if locator != bot:
       while True:
           if locator == bot:
               # print(f'Bot {bot} reached the locator: {locator} while individual moves')
               break


           cells_to_inspect = common.get_cells_to_inspect(ship_floor, open_cells, {target, locator})
           if len(cells_to_inspect) < 1:
               break


           is_beeping = common.sense_beep(bot, alpha, d_matrix)
           senses_count += 1
           best_cell = common.get_best_cell_by_probability(cells_to_inspect, d_matrix, alpha, is_beeping)
           moves_to_target = a_star.a_star_moves(ship_floor, best_cell, target)

           if moves_to_target:
               iterations += 1
               for m in moves_to_target:
                   common.move_to_direction(ship_floor, m, target)
                   bot = common.move_bot(ship_floor, m, bot)
                   move_list.append((None, m, None))
                   if locator == bot:
                       # print(f'Bot {bot} reached the locator: {locator} while individual moves')
                       break
           else:
               break


   # print(f'after localizing original bot:{original_bot}, bot:{bot}, target:{target}, locator:{locator}, move_list:{move_list}')
   # common.print_array(ship_floor)
   # finally after localization move the target to the locator
   if locator != bot:
       moves_to_target = a_star.a_star_moves(ship_floor, target, locator)
       if moves_to_target:
           iterations += 1
           for m in moves_to_target:
               common.move_to_direction(ship_floor, m, locator)
               bot = common.move_bot(ship_floor, m, bot)
               move_list.append((None, m, None))
               if locator == bot:
                   break

   # common.print_array(ship_floor)
   # print(f'after all moves bot:{bot}, target:{target}, locator:{locator}')
   # print(f'moves: {len(move_list)}, senses: {senses_count}, count: {count}')
   return (target, len(move_list), senses_count, iterations)

######## main ########
# alpha = 0.2
# size = 6
# ship_floor = [
#     [0, 1, 1, 1, 1, 1],
# [0, 1, 1, 0, 1, 1],
# [1, 1, 0, 1, 1, 1],
# [1, 1, 0, 1, 0, 1],
# [1, 1, 1, 1, 1, 0],
# [0, 1, 0, 1, 0, 0]
#               ]
# # ship_floor = generate_ship.create_ship(size, size)
# common.print_array(ship_floor)
# print(f'************')
# open_cells = common.get_open_positions(ship_floor, None)
# target =  (2, 3)  # common.median_cell(open_cells)
# locator = (2, 5) # random.choice(list(set(open_cells) - {target}))
# original_bot =  (0, 3) # random.choice(list(set(open_cells) - {target, locator}))
# run(ship_floor, alpha, locator, target, original_bot)

