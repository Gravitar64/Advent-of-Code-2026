import time


def load(file):
  grid = set()
  with open(file) as f:
    for y, zeile in enumerate(f.readlines()):
      for x, c in enumerate(zeile):
        if c != '#': continue
        grid.add((x, y))
  return grid


def dist2trees_on_same_row(x, y, puzzle):
  distances = []
  for x2, y2 in puzzle:
    if y2 != y or x2 <= x: continue
    distances.append(x2-x)
  return distances


def is_square(x, y, dist, puzzle):
  corners = {(x, y+dist), (x+dist, y+dist)}
  return corners.issubset(puzzle)


def is_rotated_square(x, y, x2, y2, puzzle):
  dx, dy = x2-x, y2-y
  corners = {(x-dy, y+dx), (x-dy+dx, y+dx+dy)}
  return corners.issubset(puzzle)


def solve(puzzle):
  part1 = part2 = 0
  for x, y in puzzle:
    for dist in dist2trees_on_same_row(x, y, puzzle):
      part1 += is_square(x, y, dist, puzzle)
    for x2, y2 in puzzle:
      if x >= x2 or y >= y2: continue
      part2 += is_rotated_square(x, y, x2, y2, puzzle)
  return part1, part1+part2


time_start = time.perf_counter()
print(f'Solution: {solve(load("day03.txt"))}')
print(f'Solved in {time.perf_counter() - time_start:.5f} Sec.')
