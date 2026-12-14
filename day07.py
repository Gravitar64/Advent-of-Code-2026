import time
import z3


def load(file):
  with open(file) as f:
    return f.read().split('\n')


def feed_the_model(puzzle):
  solver = z3.Solver()
  for row in puzzle:
    match row.split():
      case [key, _, _, pos]:
        for var, num in zip(xy(key), pos.split(',')):
          solver.add(var == int(num))

      case [key, _, pos, _, rel]:
        for var, num, r in zip(xy(key), pos.split(','), xy(rel)):
          solver.add(var == r + int(num))

      case [key, _, _, a, _, b]:
        for var, low, high in zip(xy(key), xy(a), xy(b)):
          solver.add(2 * var == low + high)

  solver.check()
  return solver.model()


def xy(var):
  return z3.Reals(f'{var}x {var}y')


def solve(puzzle):
  model = feed_the_model(puzzle)
  part1 = tuple(model[n] for n in xy('SHOVEL'))
  part2 = tuple(model[n] for n in xy('X'))
  return part1, part2


time_start = time.perf_counter()
print(f'Solution: {solve(load("day07.txt"))}')
print(f'Solved in {time.perf_counter() - time_start:.5f} Sec.')
