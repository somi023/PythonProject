import copy
import heapq
import math
import random
from collections import deque


# up, down, left, right
directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]
DECIMAL_ROUND = 4
############################################################################


def print_array(ship_floor):
   print("---------")
   for row in ship_floor:
       print(row)
############################################################################



def find_median(nums):
   sorted_lst = sorted(nums)
   size = len(sorted_lst)
   x = size // 2
   if (size <= 1):
       sorted_lst[0]
   elif size % 2 == 1:
       return sorted_lst[x]
   else:
       return (sorted_lst[x - 1] + sorted_lst[x]) // 2
############################################################################



def get_open_positions(ship_floor, target):
   positions = []
   row_size = len(ship_floor)
   col_size = len(ship_floor[0])
   for row in range(row_size):
       for col in range(col_size):
           if ship_floor[row][col] > 0 and target != (row, col):
               positions.append((row, col))
   return positions
############################################################################



def median_cell(open_cells):
   x_list = []
   y_list = []


   for open_cell in open_cells:
       x_list.append(open_cell[0])
       y_list.append(open_cell[1])
   x = find_median(x_list)
   y = find_median(y_list)


   min_dist = float('inf')
   mid_cell = open_cells[0]
   for open_cell in open_cells:
       dist = abs(open_cell[0] - x) + abs(open_cell[1] - y)
       # print(f"dist = {dist} for ({open_cell[0]}, {open_cell[1]})")
       if dist < min_dist:
           min_dist = dist
           mid_cell = open_cell
   # print(f"min_dist = {min_dist}, mid_cell = {mid_cell}")
   return mid_cell
############################################################################



def median_dead_cell(dcs):
   x_list = []
   y_list = []
   for dc in dcs:
       x_list.append(dc[0])
       y_list.append(dc[1])
   x = find_median(x_list)
   y = find_median(y_list)
   heap = []
   for dc in dcs:
       distance = abs(dc[0] - x) + abs(dc[1] - y)
       heapq.heappush(heap, (distance, dc))
   distance, dc = heapq.heappop(heap)
   return dc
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
               new_value = ship_floor[x - 1][y]
               if (new_value == 0):
                   # print(f"cant move to position {x-1}, {y}")
                   continue
               elif (new_value == -1):
                   # print(f"moving to empty position {x-1}, {y}")
                   ship_floor[x - 1][y] = current_value
                   ship_floor[x][y] = - 1
               else:
                   ship_floor[x - 1][y] = current_value + new_value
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
               new_value = ship_floor[x + 1][y]
               if (new_value == 0):
                   # print(f"cant move to position {x+1}, {y}")
                   continue
               elif (new_value == -1):
                   # print(f"moving to empty position {x+1}, {y}")
                   ship_floor[x + 1][y] = current_value
                   ship_floor[x][y] = - 1
               else:
                   ship_floor[x + 1][y] = current_value + new_value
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

############################################################################
def move_to_direction(ship_floor, move, target):
   if (move == (0, -1)):
       move_left(ship_floor, target)
   elif (move == (0, 1)):
       move_right(ship_floor, target)
   elif (move == (-1, 0)):
       move_up(ship_floor, target)
   elif (move == (1, 0)):
       move_down(ship_floor, target)

############################################################################
def get_map(ship_floor):
   rights = []
   lefts = []
   ups = []
   downs = []


   four_dirs = []
   three_dirs = []
   two_dirs = []
   one_dirs = []
   blocked_cells = []
   open_cells = []


   size = len(ship_floor)
   max_rows = len(ship_floor)
   max_cols = len(ship_floor[0])
   for x in range(max_rows):
       for y in range(max_cols):
           if (ship_floor[x][y] == 0):
               blocked_cells.append((x, y))
               continue
           open_cells.append((x, y))
           count = 0
           for dx, dy in directions:
               nx, ny = x + dx, y + dy
               if 0 <= nx < size and 0 <= ny < size and ship_floor[nx][ny] != 0:
                   if (dx, dy) == (0, 1):
                       rights.append((x, y))
                       count += 1
                   elif (dx, dy) == (0, -1):
                       lefts.append((x, y))
                       count += 1
                   elif (dx, dy) == (1, 0):
                       downs.append((x, y))
                       count += 1
                   elif (dx, dy) == (-1, 0):
                       ups.append((x, y))
                       count += 1
           if count == 1:
               one_dirs.append((x, y))
           elif count == 2:
               two_dirs.append((x, y))
           elif count == 3:
               three_dirs.append((x, y))
           elif count == 4:
               four_dirs.append((x, y))
   return rights, lefts, ups, downs, one_dirs, two_dirs, three_dirs, four_dirs, blocked_cells, open_cells

############################################################################
def get_possible_move_matrix(ship_floor):
   (rights, lefts, ups, downs, one_dirs, two_dirs, three_dirs, four_dirs, blocked_cells, open_cells) = get_map(
       ship_floor)
   return (rights, lefts, ups, downs, one_dirs, two_dirs, three_dirs, four_dirs)

############################################################################
def print_moves(moves):
   result = "START"
   for move in moves:
       if (move == (0, 1)):
           result += '->R'
       elif move == (0, -1):
           result += '->L'
       elif (move == (1, 0)):
           result += '->D'
       elif (move == (-1, 0)):
           result += '->U'
   return result

############################################################################
def get_bounds(ship_floor, dir, median):
   if (dir == "TL"):
       x_min = 0
       y_min = 0
       x_max = median[0]
       y_max = median[1]
   elif (dir == "BL"):
       x_min = median[0]
       y_min = 0
       x_max = len(ship_floor)
       y_max = median[1]
   elif (dir == "BR"):
       x_min = median[0]
       y_min = median[1]
       x_max = len(ship_floor)
       y_max = len(ship_floor)
   else:
       x_min = 0
       y_min = median[1]
       x_max = median[0]
       y_max = len(ship_floor)
   return (x_min, y_min, x_max, y_max)

############################################################################
def evaluate_dead_cells(ship_floor, dcs):
   new_dcs = []
   for dc in dcs:
       if (ship_floor[dc[0]][dc[1]] > 0):
           new_dcs.append((dc[0], dc[1]))
   return new_dcs

############################################################################
def is_beep(probability):
   return random.random() < probability

############################################################################
def beep_probability(d, alpha):
   return math.exp(-(alpha) * (d - 1))
############################################################################


def sense_beep(bot, alpha, dist_matrix):
   d = dist_matrix[bot[0]][bot[1]]
   return is_beep(beep_probability(d, alpha))

############################################################################
def bayes_posterior(d_values, priors, alpha, is_beep):
   if is_beep:
       likelihoods = [round(beep_probability(d, alpha), DECIMAL_ROUND) for d in d_values]
   else:
       likelihoods = [round((1.00 - beep_probability(d, alpha)), DECIMAL_ROUND) for d in d_values]


   # print(f'alpha:{alpha}, distances: {d_values}')
   marginal = round(sum(p * l for p, l in zip(priors, likelihoods)), DECIMAL_ROUND)
   # print(f'priors: {priors} | likelihoods: {likelihoods} | marginal: {marginal}')


   if marginal == 0:
       posterior = [0 for p, l in zip(priors, likelihoods)]
   else:
       posterior = [round((p * l) / marginal, DECIMAL_ROUND) for p, l in zip(priors, likelihoods)]
   # print(f'posterior {posterior}')
   return posterior

############################################################################
def get_the_highest_probabilty(open_cells, posteriors):
   highest = max(posteriors)
   for x in range(len(posteriors)):
       if posteriors[x] == highest:
           return open_cells[x]

############################################################################
def get_distances(cells_to_inspect, target):
   distances = []
   for (x, y) in cells_to_inspect:
       distances.append(round(math.dist((x, y), target), DECIMAL_ROUND))
   return distances

############################################################################



def get_dist_from_matrix(cells_to_inspect, dist_matrix):
   distances = []
   for (x, y) in cells_to_inspect:
       distances.append(dist_matrix[x][y])
   return distances

############################################################################



def get_prob_matrix(open_cells, locator, alpha, is_beep, dist_matrix):
   cells_to_inspect = list(set(open_cells) - {locator})
   if cells_to_inspect:
       distances = get_dist_from_matrix(cells_to_inspect, dist_matrix)
       # print(f'cells_to_inspect: {cells_to_inspect}')
       # print(f'distances: {distances}')
       priors = [round(1.0 / len(cells_to_inspect), DECIMAL_ROUND) for x in cells_to_inspect]
       # print(f'priors: {priors}')
       posteriors = bayes_posterior(distances, priors, alpha, is_beep)
       return (cells_to_inspect, distances, posteriors)
   else:
       return (None, None, None)

############################################################################
def get_posteriors(cells_to_inspect, alpha, is_beep, dist_matrix):
   if cells_to_inspect:
       distances = get_dist_from_matrix(cells_to_inspect, dist_matrix)
       # print(f'cells_to_inspect: {cells_to_inspect}')
       # print(f'distances: {distances}')
       priors = [round(1.0 / len(cells_to_inspect), DECIMAL_ROUND) for x in cells_to_inspect]
       # print(f'priors: {priors}')
       posteriors = bayes_posterior(distances, priors, alpha, is_beep)
       return posteriors
   else:
       return None

############################################################################
def get_cells_to_inspect(ship_floor, open_cells, inspected):
   cells_to_inspect = []
   for (i, j) in list(set(open_cells) - inspected):
       if (ship_floor[i][j] > 0):
           cells_to_inspect.append((i, j))
   return cells_to_inspect

############################################################################

def get_posterior_sum(cells_to_inspect, cells_to_select, alpha, d_matrix):
   priors = [round(1.0 / len(cells_to_inspect), DECIMAL_ROUND) for x in cells_to_inspect]
   distances = get_dist_from_matrix(cells_to_inspect, d_matrix)
   beep_posteriors = bayes_posterior(distances, priors, alpha, True)
   no_beep_posteriors = bayes_posterior(distances, priors, alpha, False)
   beep_posterior_sum = 0
   no_beep_posterior_sum = 0
   for i in range(len(cells_to_inspect)):
       if cells_to_inspect[i] in cells_to_select:
           beep_posterior_sum += beep_posteriors[i]
           no_beep_posterior_sum += no_beep_posteriors[i]
   return (beep_posterior_sum, no_beep_posterior_sum)
############################################################################

def get_posterior_avg(cells_to_inspect, alpha, d_matrix):
   priors = [round(1.0 / len(cells_to_inspect), DECIMAL_ROUND) for x in cells_to_inspect]
   distances = get_dist_from_matrix(cells_to_inspect, d_matrix)
   beep_posteriors = bayes_posterior(distances, priors, alpha, True)
   no_beep_posteriors = bayes_posterior(distances, priors, alpha, False)
   # print(f'beep_posteriors for type: {agg}')
   # print_posterior_array(d_matrix, cells_to_inspect, beep_posteriors)
   # print(f'no_beep_posteriors for type: {agg}')
   # print_posterior_array(d_matrix, cells_to_inspect, no_beep_posteriors)
   # print('------------------------')


   beep_posterior_avg = round(sum(beep_posteriors) / len(beep_posteriors), DECIMAL_ROUND)
   no_beep_posterior_avg = round(sum(no_beep_posteriors) / len(no_beep_posteriors), DECIMAL_ROUND)
   # print(f'beep_posterior_avg: {beep_posterior_avg}, no_beep_posterior_avg: {no_beep_posterior_avg}')
   return (beep_posterior_avg, no_beep_posterior_avg)

############################################################################

def get_prior_avg(cells_to_inspect, alpha, d_matrix):
   d_values = get_dist_from_matrix(cells_to_inspect, d_matrix)
   beep_priors = [round(beep_probability(d, alpha), DECIMAL_ROUND) for d in d_values]
   no_beep_priors = [round((1.00 - beep_probability(d, alpha)), DECIMAL_ROUND) for d in d_values]
   beep_prior_avg = sum(beep_priors) / len(beep_priors)
   no_beep_prior_avg = sum(no_beep_priors) / len(no_beep_priors)
   return beep_prior_avg, no_beep_prior_avg

############################################################################


def find_best_move_by_probability(ship_floor, open_cells, moves, target, alpha, d_matrix):
   move_list = []
   cur_cells_to_inspect = get_cells_to_inspect(ship_floor, open_cells, {target})
   (cur_beep, cur_no_beep) = get_posterior_avg(cur_cells_to_inspect, alpha, d_matrix)
   # print(f'current_beep = {cur_beep} cur_no_beep = {cur_no_beep}, cells_to_inspect: {cur_cells_to_inspect}')
   # print('##############################################################################################')
   for move in moves:
       # print(f"testing for current move: {move}")
       current_floor = copy.deepcopy(ship_floor)
       move_to_direction(current_floor, move, target)
       # print_array(current_floor)
       cur_cells_to_inspect = get_cells_to_inspect(current_floor, open_cells, {target})


       if (len(cur_cells_to_inspect) == 0):
           continue
       (new_beep, new_no_beep) = get_posterior_avg(cur_cells_to_inspect, alpha, d_matrix)
       # print(f'after imaginary moving: {move} , current_beep = {new_beep} cur_no_beep = {new_no_beep}, cells_to_inspect: {cur_cells_to_inspect}')
       move_list.append((move, new_beep, new_no_beep))
   #     print('===========================================================================================')
   # print('##############################################################################################')
   # print(f'final list = {move_list}')


   best_beep_move = max(move_list, key=lambda e: e[1] - cur_beep)
   best_no_beep_move = max(move_list, key=lambda e: e[2] - cur_no_beep)
   # print(f'best beep move = {best_beep_move} and best no_beep_move = {best_no_beep_move}')
   return (best_beep_move, best_no_beep_move)


############################################################################

def get_possible_dirs(cells_to_inspect, rights, lefts, ups, downs):
   dirs = []
   possible_rights = list(set(cells_to_inspect) & set(rights))
   possible_lefts = list(set(cells_to_inspect) & set(lefts))
   possible_ups = list(set(cells_to_inspect) & set(ups))
   possible_downs = list(set(cells_to_inspect) & set(downs))
   if len(possible_rights) > 0:
       dirs.append((0, 1))
   if len(possible_lefts) > 0:
       dirs.append((0, -1))
   if len(possible_ups) > 0:
       dirs.append((-1, 0))
   if len(possible_downs) > 0:
       dirs.append((1, 0))
   return dirs
############################################################################

def get_possible_dirs_for_cell(target, rights, lefts, ups, downs):
   dirs = []
   if target in rights:
       dirs.append((0, 1))
   if target in lefts:
       dirs.append((0, -1))
   if target in ups:
       dirs.append((-1, 0))
   if target in downs:
       dirs.append((1, 0))
   return dirs

############################################################################
def get_best_move(cells_to_inspect, rights, lefts, ups, downs):
   possible_rights = list(set(cells_to_inspect) & set(rights))
   possible_lefts = list(set(cells_to_inspect) & set(lefts))
   possible_ups = list(set(cells_to_inspect) & set(ups))
   possible_downs = list(set(cells_to_inspect) & set(downs))
   max_dir = max(len(possible_rights), len(possible_lefts), len(possible_ups), len(possible_downs))
   # print(f'possible_rights {possible_rights}')
   # print(f'possible_lefts {possible_lefts}')
   # print(f'possible_ups {possible_ups}')
   # print(f'possible_downs {possible_downs}')
   if (max_dir == len(possible_rights)):
       return (0, 1)
   elif (max_dir == len(possible_lefts)):
       return (0, -1)
   elif (max_dir == len(possible_ups)):
       return (-1, 0)
   elif (max_dir == len(possible_downs)):
       return (1, 0)

############################################################################
def move_bot(ship_floor, move, bot):
   x = bot[0]
   y = bot[1]
   if (move == (0, -1)):
       if (y - 1 >= 0 and ship_floor[x][y - 1] != 0):
           return (x, y - 1)
   elif (move == (0, 1)):
       if (y + 1 < len(ship_floor[0]) and ship_floor[x][y + 1] != 0):
           return (x, y + 1)
   elif (move == (-1, 0)):
       if (x - 1 >= 0 and ship_floor[x - 1][y] != 0):
           return (x - 1, y)
   elif (move == (1, 0)):
       if (x + 1 < len(ship_floor[0]) and ship_floor[x + 1][y] != 0):
           return (x + 1, y)
   return bot

############################################################################
def find_best_neighbor(ship_floor, locator, rights, lefts, ups, downs):
   max_rows = len(ship_floor)
   max_cols = len(ship_floor[0])
   x = locator[0]
   y = locator[1]
   neighbors = []
   dir_count = []


   for dx, dy in directions:
       nx, ny = x + dx, y + dy
       if (nx >= 0 and nx < max_rows and ny >= 0 and ny < max_cols):
           if (ship_floor[nx][ny] != 0):
               neighbors.append((nx, ny))
   max_count = 0
   for n in neighbors:
       count = 0
       if (n in rights):
           count = count + 1
       if (n in lefts):
           count = count + 1
       if (n in ups):
           count = count + 1
       if (n in downs):
           count = count + 1
       dir_count.append(count)
       if (max_count < count):
           max_count = count
   for i in range(len(neighbors)):
       if max_count == dir_count[i]:
           return neighbors[i]

############################################################################
def get_farthest_pair(coordinates, target):
   max_dist = 0
   farthest_pair = None
   for coordinate in coordinates:
       dist = abs(target[0] - coordinate[0]) + abs(target[1] - coordinate[1])
       if dist >= max_dist:
           max_dist = dist
           farthest_pair = coordinate
   return farthest_pair

############################################################################


def get_moves_to_target(d_matrix, best_cell, target):
   moves = []
   while True:
       if best_cell == target:
           break
       x = best_cell[0]
       y = best_cell[1]
       min_dist = d_matrix[x][y]
       for dx, dy in directions:
           nx = x + dx
           ny = y + dy
           if (nx >= 0 and nx < len(d_matrix) and ny >= 0 and ny < len(d_matrix)):
               if (d_matrix[nx][ny] != None):
                   if (min_dist > d_matrix[nx][ny]):
                       min_dist = d_matrix[nx][ny]
                       best_cell = (nx, ny)


       if (best_cell == (x, y)):
           break
       else:
           moves.append((best_cell[0] - x, best_cell[1] - y))
   return moves

############################################################################

def get_distance_matrix(grid, start):
   max_len = len(grid)
   dist_matrix = [[None for _ in range(max_len)] for _ in range(max_len)]
   queue = deque([start])
   x = start[0]
   y = start[1]
   dist_matrix[x][y] = 0


   while queue:
       x, y = queue.popleft()
       for dx, dy in directions:
           nx, ny = x + dx, y + dy
           if 0 <= nx < max_len and 0 <= ny < max_len and grid[nx][ny] != 0 and dist_matrix[nx][ny] is None:
               dist_matrix[nx][ny] = dist_matrix[x][y] + 1
               queue.append((nx, ny))


   return dist_matrix

############################################################################

def get_best_cell_by_probability(cells_to_inspect, d_matrix, alpha, is_beeping):
   best_cell = cells_to_inspect[0]
   if is_beeping:
       best_prob = round(beep_probability(d_matrix[best_cell[0]][best_cell[1]], alpha), DECIMAL_ROUND)
   else:
       best_prob = round(1.0 - beep_probability(d_matrix[best_cell[0]][best_cell[1]], alpha), DECIMAL_ROUND)


   for i in cells_to_inspect:
       d = d_matrix[i[0]][i[1]]
       if is_beeping:
           cur_prob = round(beep_probability(d, alpha), DECIMAL_ROUND)
       else:
           cur_prob = round(1.0 - beep_probability(d, alpha), DECIMAL_ROUND)
       if cur_prob < best_prob:
           best_cell = i
           best_prob = cur_prob
   return best_cell

############################################################################
def print_posterior_array(d_matrix, cells_to_inspect, posteriors):
   posterior_matrix = [[None for x in range(len(d_matrix[0]))] for y in range(len(d_matrix))]
   for i in range(len(cells_to_inspect)):
       (x, y) = cells_to_inspect[i]
       posterior_matrix[x][y] = posteriors[i]
   print_array(posterior_matrix)

