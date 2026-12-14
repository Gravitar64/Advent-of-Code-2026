import time
import z3


def load(file):
  with open(file) as f:
    return f.read().split('\n')


def xy(s):
  return z3.Reals(f'{s}_x {s}_y')


def feed_the_model(puzzle):
  solver = z3.Solver()
  for row in puzzle:
    match row.split():
      case [key, _, _, nums]:
        for var, num in zip(xy(key), nums.split(',')):
          solver.add(var == int(num))
      
      case [key, _, nums, _, b]:
        for var, num, ref in zip(xy(key), nums.split(','), xy(b)):
          solver.add(var == ref + int(num))
      
      case [key, _, _, a, _, b]:
        for var, low, high in zip(xy(key), xy(a), xy(b)):
          solver.add(var == (low + high) / 2)

  solver.check()
  return solver.model()


def solve(puzzle):
  model = feed_the_model(puzzle)
  part1 = tuple(model[v] for v in xy('SHOVEL'))
  part2 = tuple(model[v] for v in xy('X'))
  return part1, part2


time_start = time.perf_counter()
print(f'Solution: {solve(load("day07.txt"))}')
print(f'Solved in {time.perf_counter() - time_start:.5f} Sec.')
