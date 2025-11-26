from backup import common


############################################################################




def run(ship_floor, alpha, locator, original_bot):

   move_list = []


   (rights, lefts, ups, downs, one_dirs, two_dirs, three_dirs, four_dirs, blocked_cells, open_cells) = common.get_map(
       ship_floor)


   target = locator
   d_matrix = common.get_distance_matrix(ship_floor, target)
   # common.print_array(d_matrix)


   bot = original_bot
   cells_to_inspect = open_cells
   # print(f"open cells: {open_cells}, target: {target}, bot: {original_bot}")


   count = 0
   prev_avg = 0
   prev_cell_location_count = len(open_cells)
   senses_count = 0
   while True:
       if (target == bot):
           # print(f'Target reached bot..')
           break


       probable_moves = common.get_possible_dirs(cells_to_inspect, rights, lefts, ups, downs)
       move_tuple = common.find_best_move_by_probibility(ship_floor, open_cells, probable_moves, target, alpha, d_matrix)
       if (move_tuple == None):
           # print(f'No more moves left..')
           break


       is_beeping = common.sense_beep(bot, alpha, d_matrix)
       senses_count = senses_count + 1
       count = count + 1
       if is_beeping:
           # print(f'moving to: {move_tuple}..... is_beeping: {is_beeping}')
           current_move = move_tuple[0][0]
           current_avg = move_tuple[0][1]
           common.move_to_direction(ship_floor, current_move, target)
           bot = common.move_bot(ship_floor, current_move, bot)
           move_list.append((is_beeping, current_move, current_avg))
       else:
           # print(f'moving to: {move_tuple}..... is_beeping: {is_beeping}')
           current_move = move_tuple[1][0]
           current_avg = move_tuple[1][2]
           common.move_to_direction(ship_floor, current_move, target)
           bot = common.move_bot(ship_floor, current_move, bot)
           move_list.append((is_beeping, current_move, current_avg))


       # common.print_array(ship_floor)
       # print(f'new bot position: {bot} after moving {current_move} and current avg: {current_avg}')
       cells_to_inspect = common.get_cells_to_inspect(ship_floor, open_cells, [target])


       if prev_cell_location_count > len(cells_to_inspect):
           prev_cell_location_count = len(cells_to_inspect)
       else:
           if current_avg > prev_avg:
               prev_avg = current_avg
           else:
               # print(f'No chance of coalescing or improving the probability.. so stopping')
               break


   # print(f"--- final ship after {iter} iterations of coalescing ---------")
   # common.print_array(ship_floor)


   # start identifying individual cells and move it towards the target
   while True:
       if (target == bot):
           # print(f'Target reached bot exiting..')
           break


       cells_to_inspect = common.get_cells_to_inspect(ship_floor, open_cells, [target])
       if len(cells_to_inspect) < 1:
           # print(f'cells_to_inspect: {len(cells_to_inspect)}')
           break
       is_beeping = common.sense_beep(bot, alpha, d_matrix)
       senses_count = senses_count + 1
       best_cell = common.get_best_cell_by_probability(cells_to_inspect, d_matrix, alpha, is_beeping)
       moves_to_target = common.get_moves_to_target(d_matrix, best_cell, target)
       if moves_to_target:
           count = count + 1
           # print(f'best_cell: {best_cell}, moves to target:{moves_to_target}')
           for m in moves_to_target:
               common.move_to_direction(ship_floor, m, target)
               bot = common.move_bot(ship_floor, m, bot)
               move_list.append((None, m, None))
               if (target == bot):
                   # print(f'Target reached bot..')
                   break
       else:
           # print(f'No More moves possible..')
           break


   # print(f"move list: {move_list}")
   # print(f'original bot:{original_bot}, new bot: {bot}')
   # common.print_array(ship_floor)
   # print(f'Total moves:{len(move_list)} , Total senses: {senses_count}')
   return (target, len(move_list), senses_count, count)


######## main ########
# alpha = 0.2
# ship_floor = [
#         [1, 1, 0, 1],
#         [1, 1, 1, 1],
#         [0, 1, 0, 1],
#         [0, 1, 1, 0]
#     ]
#
#
# locator = (2,1)  #random.choice(open_cells)
# original_bot = (0, 1)  # random.choice(list(set(open_cells) - {target}))
# run(ship_floor, alpha, locator, original_bot)
