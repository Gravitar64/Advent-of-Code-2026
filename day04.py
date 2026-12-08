import time


def load(file):
  with open(file) as f:
    return [row.strip() for row in f.readlines()]


def shortest_sequence(bc):
  for size in range(1, len(bc)+1):
    for offset in range(size):
      if len(set(bc[offset::size])-{'?'}) > 1: break
    else:
      return size


def solve(puzzle):
  part1 = sum(shortest_sequence(bc) for bc in puzzle)
  part2 = shortest_sequence(''.join(bc for bc in puzzle))
  return part1, part2


time_start = time.perf_counter()
print(f'Solution: {solve(load("day04.txt"))}')
print(f'Solved in {time.perf_counter() - time_start:.5f} Sec.')
