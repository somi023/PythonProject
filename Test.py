import random
from datetime import datetime
import common
import generate_ship
import locator_and_bot_moves
import sowmyas_median
import copy
import move_by_probability


def print_stats(stats):
  with open("data.csv", "w") as f:
      f.write("Strategy,Alpha,MoveCount,SenseCount,ActionCount,Iterations,Time-taken(ms)\n")
      for stat in stats:
          f.write(f"{stat[0]},{stat[1]},{stat[2]},{stat[3]},{stat[4]},{stat[5]},{stat[6]}\n")

################# MAIN ####################
if __name__ == '__main__':

    statistics = []
    # sizes = [5, 10, 25, 50, 100, 150, 200]
    # sizes = [ 25, 50, 75, 125]
    # sizes = [ 10, 20, 40, 55, 65, 75,90, 100, 120, 150, 175]
    # sizes = [10, 20, 30, 50]
    # alphas = [0.2, 0.22, 0,25, 0.28, 0.31, 0.34, .40, 0.47, 0.58, 0.71]
    # alphas = [0.25, 0.50, 0.75, 1]
    # alphas = [0.1, 0.12, 0.15, 0.2, 0.25, 0.29, 0.3]
    alphas = [0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.8, 1.0]
    # alphas = [1, 2, 3, 4, 0.5, 0.6, 0.8, 1.0]
    ship_size = 150
    run_count = 10

for i in range(run_count):

   ship_floor = generate_ship.create_ship(ship_size, ship_size)  ############## CREATE_SHIP
   dead_ends = generate_ship.detect_dead_cells(ship_floor)

   if(len(dead_ends) == 0):
       continue

   ##
   start_time = datetime.now()
   current_ship_floor = copy.deepcopy(ship_floor)
   (target, opt_move_count, opt_iterations) = sowmyas_median.run(current_ship_floor)
   end_time = datetime.now()
   opt_milliseconds = int((end_time - start_time).total_seconds() * 1000)

   for alpha in alphas:

       statistics.append(("SOWMYA'S OPTIMAL(PROJECT1)", alpha, opt_move_count, 0, opt_move_count, opt_iterations, opt_milliseconds))

       ##
       start_time = datetime.now()
       current_ship_floor = copy.deepcopy(ship_floor)
       locator = random.choice(list(set(common.get_open_positions(current_ship_floor, target)) - {target}))
       original_bot = random.choice(list(set(common.get_open_positions(current_ship_floor, target)) - {target, locator}))

       (target1, move_count, sense_count, iterations) = move_by_probability.run(current_ship_floor, alpha, locator, target, original_bot)
       end_time = datetime.now()
       milliseconds = int((end_time - start_time).total_seconds() * 1000)
       statistics.append(("MOVE BY PROBABILITY", alpha, move_count, sense_count, (move_count+sense_count), iterations, milliseconds))


       ##
       start_time = datetime.now()
       current_ship_floor = copy.deepcopy(ship_floor)
       (target2, move_count, sense_count, iterations) = locator_and_bot_moves.run(current_ship_floor, alpha, locator, target, original_bot)
       end_time = datetime.now()
       milliseconds = int((end_time - start_time).total_seconds() * 1000)
       statistics.append(("LOCATOR AND BOT MOVE BY PROBABILITY", alpha, move_count, sense_count, (move_count+sense_count), iterations, milliseconds))
       print(f"completed size:{ship_size}, alpha: {alpha}, {i} times at {datetime.now()}")

print_stats(statistics)



