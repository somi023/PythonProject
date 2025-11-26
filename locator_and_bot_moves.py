import common
import heapq




############################################################################


def get_cells_in_dirs(cells_to_inspect, target):
 x = target[0]
 y = target[1]
 rights, lefts, ups, downs = [], [], [], []
 for i in cells_to_inspect:
     if i[0] < x:
         ups.append(i)
     if i[0] > x:
         downs.append(i)
     if i[1] < y:
         lefts.append(i)
     if i[1] > y:
         rights.append(i)
 return (rights, lefts, ups, downs)
############################################################################


def get_posterior_sum_for_dirs(cur_cells_to_inspect, target, alpha, d_matrix, dirs):


 posteriors = []
 (right_cells, left_cells, up_cells, down_cells) = get_cells_in_dirs(cur_cells_to_inspect, target)


 if (0, -1) in dirs:
     (cur_beep, cur_no_beep) = common.get_posterior_sum(cur_cells_to_inspect, left_cells, alpha, d_matrix)
     posteriors.append(((0, -1), (cur_beep, cur_no_beep))) # for rights, locator move left
 if (0, 1) in dirs:
     (cur_beep, cur_no_beep) = common.get_posterior_sum(cur_cells_to_inspect, right_cells, alpha, d_matrix)
     posteriors.append(((0, 1), (cur_beep, cur_no_beep))) # for rights, locator move right
 if (1, 0) in dirs:
     (cur_beep, cur_no_beep) = common.get_posterior_sum(cur_cells_to_inspect, down_cells, alpha, d_matrix)
     posteriors.append(((1, 0), (cur_beep, cur_no_beep))) # for rights, locator move down
 if (-1, 0) in dirs:
     (cur_beep, cur_no_beep) = common.get_posterior_sum(cur_cells_to_inspect, up_cells, alpha, d_matrix)
     posteriors.append(((-1, 0), (cur_beep, cur_no_beep))) # for rights, locator move up

 return posteriors

############################################################################
def move_locator(ship_floor, move, target):
 x = target[0]
 y = target[1]
 new_target = target
 old_val = ship_floor[x][y]
 if (move == (0, -1)):
     if (y - 1 >= 0 and ship_floor[x][y - 1] != 0):
         new_target = (x, y - 1)
 elif (move == (0, 1)):
     if (y + 1 < len(ship_floor[0]) and ship_floor[x][y + 1] != 0):
         new_target = (x, y + 1)
 elif (move == (-1, 0)):
     if (x - 1 >= 0 and ship_floor[x - 1][y] != 0):
         new_target = (x - 1, y)
 elif (move == (1, 0)):
     if (x + 1 < len(ship_floor[0]) and ship_floor[x + 1][y] != 0):
         new_target = (x + 1, y)


 if new_target == target:
     return target

 new_val = ship_floor[new_target[0]][new_target[1]]

 if(new_val > 0):
     ship_floor[new_target[0]][new_target[1]] = new_val + old_val if old_val > 0 else new_val
     ship_floor[target[0]][target[1]] = -1
 elif(new_val < 0):
     ship_floor[new_target[0]][new_target[1]] = old_val
     ship_floor[target[0]][target[1]] = -1
 else:
     return target
 return new_target
############################################################################


def best_locator_move(target, posteriors, is_beeping, cells_inspected):


    if is_beeping:
        best = max(posteriors, key=lambda e: e[1][0])
    else:
        best = max(posteriors, key=lambda e: e[1][1])
    nx = target[0] + best[0][0]
    ny = target[1] + best[0][1]
    if ((nx, ny) in cells_inspected):
        return None

    return best
############################################################################


def possible_dirs(target, four_dirs, three_dirs, two_dirs, one_dirs):
 if (target in four_dirs):
     return -4
 elif (target in three_dirs):
     return -3
 elif (target in two_dirs):
     return -2
 elif (target in one_dirs):
     return -1
 else:
     return 0
############################################################################

def get_merge_move(ship_floor, target, bot, move_list, four_dirs, three_dirs, two_dirs, one_dirs):
 # merges all the neighboring bot cells into target
 cells_to_check = []
 for i in common.directions:
     nx = target[0] + i[0]
     ny = target[1] + i[1]
     if (nx >= 0 and nx < len(ship_floor) and ny >= 0 and ny < len(ship_floor[0]) and ship_floor[nx][ny] > 0):
         heapq.heappush(cells_to_check, (possible_dirs((nx, ny), four_dirs, three_dirs, two_dirs, one_dirs), i))


 while cells_to_check:
   i = heapq.heappop(cells_to_check)[1]
   j = (-i[0], -i[1])
   # print(f'merging {(nx,ny)} into {target}')
   common.move_to_direction(ship_floor, j, target)
   bot = common.move_bot(ship_floor, j, bot)
   move_list.append((None, j, None))
   if(bot == target):
       return bot
 return bot
############################################################################


def move_the_closest_bot(ship_floor, cells_to_inspect, d_matrix, target, bot, move_list):


 closest_cell = min(cells_to_inspect, key=lambda e: d_matrix[e[0]][e[1]])
 moves_to_target = common.get_moves_to_target(d_matrix, closest_cell, target)
 if moves_to_target:
     # print(f'closest_cell: {closest_cell}, moves to target:{moves_to_target}')
     for m in moves_to_target:
         common.move_to_direction(ship_floor, m, target)
         bot = common.move_bot(ship_floor, m, bot)
         move_list.append((None, m, None))
         if (target == bot):
             # print(f'Target reached bot..')
             return (bot, True)
     return (bot, False)
 else:
     return (None, False)
############################################################################


def update_neighbors(ship_floor, locator, cells_to_inspect):

   for i in common.directions:
       nx = locator[0] + i[0]
       ny = locator[1] + i[1]
       if ((nx, ny) in cells_to_inspect):
           cur = ship_floor[nx][ny]
           if (cur > 0):
               ship_floor[locator[0]][locator[1]] = cur + ship_floor[locator[0]][locator[1]]
               ship_floor[nx][ny] = -1

############################################################################
def run(ship_floor, alpha, locator, target, original_bot):

    move_list = []
    (rights, lefts, ups, downs, one_dirs, two_dirs, three_dirs, four_dirs, blocked_cells, open_cells) = common.get_map(ship_floor)


    d_matrix = common.get_distance_matrix(ship_floor, locator)
    # common.print_array(d_matrix)
    bot = original_bot
    cells_to_inspect = open_cells
    # print(f"open cells: {open_cells}, target: {target}, bot: {original_bot}")
    count = 0
    prev_avg = 0
    prev_cell_location_count = len(open_cells)
    senses_count = 0
    while True:
        if (locator == bot):
            # print(f'bot reached locator..')
            break


        probable_moves = common.get_possible_dirs(cells_to_inspect, rights, lefts, ups, downs)
        move_tuple = common.find_best_move_by_probability(ship_floor, open_cells, probable_moves, target, alpha, d_matrix)
        if (move_tuple == None):
            # print(f'No more moves left..')
            break


        is_beeping = common.sense_beep(bot, alpha, d_matrix)
        senses_count = senses_count + 1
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
        cells_to_inspect = common.get_cells_to_inspect(ship_floor, open_cells, {target, locator})


        if (prev_cell_location_count > len(cells_to_inspect)):
            prev_cell_location_count = len(cells_to_inspect)
        else:
            if current_avg > prev_avg:
                prev_avg = current_avg
            else:
                # print(f'No chance of coalescing or improving the probability.. so stopping')
                break
        count = count + 1


    # print(f"--- final ship after {count} iterations of coalescing ---------")
    # common.print_array(ship_floor)
    # print(f'original bot:{original_bot}, new bot: {bot}, locator: {locator}, target:{target}')
    # print(f'Total moves:{len(move_list)} , Total senses: {senses_count}')
    # print(f"move_list: {move_list}")
    # print(f"*****************************************************************")
    # start moving the locator towards cells


    cells_inspected = set()
    while True:
        if (locator == bot):
            # print(f'bot reached locator exiting..')
            break

        is_beeping = common.sense_beep(bot, alpha, d_matrix)
        senses_count = senses_count + 1

        # print(f'bot:{bot} , locator: {locator}, is_beeping: {is_beeping}')
        if not is_beeping:
            update_neighbors(ship_floor, locator, cells_to_inspect)
        else:
            bot = get_merge_move(ship_floor, locator, bot, move_list, four_dirs, three_dirs, two_dirs, one_dirs)

        if (locator == bot):
            # print(f'bot reached the locator exiting..')
            break

        cells_inspected.add(locator)
        cells_to_inspect = common.get_cells_to_inspect(ship_floor, open_cells, cells_inspected)

        if len(cells_to_inspect) < 1:
            # print(f'no more cells to inspect')
            break

        dirs = common.get_possible_dirs_for_cell(locator, rights, lefts, ups, downs)
        posteriors = get_posterior_sum_for_dirs(cells_to_inspect, locator, alpha, d_matrix, dirs)

        # print(f'dirs: {dirs}, posteriors: {posteriors}, is_beeping:{is_beeping}')
        best_lm = best_locator_move(locator, posteriors, is_beeping, cells_inspected)

        if best_lm != None:
            # print(f'locator: {locator}, target move:{best_lm}')
            locator = move_locator(ship_floor, best_lm[0], locator)
            d_matrix = common.get_distance_matrix(ship_floor, locator)
            cells_inspected.add(locator)
            move_list.append((is_beeping, best_lm[0], -1.0))
            # print(f'new target: {target}, bot: {bot}')
        else:
            # print(f'Locator cannot be moved. Locator in:{locator}, bot in: {bot} so moving the closest bot location..')
            # print(f'Total moves:{len(move_list)} , Total senses: {senses_count}')
            # common.print_array(ship_floor)
            (bot, is_target_reached) = move_the_closest_bot(ship_floor, cells_to_inspect, d_matrix, locator, bot, move_list)
            # reset the cells already inspected.
            cells_inspected = {locator}
            if is_target_reached:
                # print(f'Target reached bot exiting..')
                break
            if(bot == None):
                # print(f'Cannot move bot locations exiting..')
                break

        # common.print_array(ship_floor)
        count = count + 1

    # print(f"*****************************************************************")
    # print(f'original bot:{original_bot}, new bot: {bot}, locator: {locator}, target:{target}')
    # print(f"--- final ship after moving the locator ---------")
    # common.print_array(ship_floor)
    # print(f'Total moves:{len(move_list)} , Total senses: {senses_count}')
    return (target, len(move_list), senses_count, count)
######## main ########
# ship_floor = [
#         [1, 1, 0, 1],
#         [1, 1, 1, 1],
#         [0, 1, 0, 1],
#         [0, 1, 1, 0]
#     ]
# alpha = 0.8
# ship_floor = [
#    [1, 1, 0, 1],
#    [1, 1, 1, 1],
#    [0, 1, 0, 1],
#    [1, 1, 1, 0]
# ]
# locator = (1, 1)  # random.choice(open_cells)
# target = (1, 2)
# original_bot = (2, 3)  # random.choice(list(set(open_cells) - {target}))
# run(ship_floor, alpha, locator, target, original_bot)
#
