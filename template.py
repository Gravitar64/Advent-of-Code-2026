import time

def load(file):
  with open(file) as f:
    pass


def solve(puzzle):
  print(puzzle)


time_start = time.perf_counter()
print(f'Solution: {solve(load("day01.txt"))}')
print(f'Solved in {time.perf_counter() - time_start:.5f} Sec.')
