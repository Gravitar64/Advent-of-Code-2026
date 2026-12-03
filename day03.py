import time


def load(file):
  with open(file) as f:
    return {(x, y) for y, z in enumerate(f.readlines()) for x, c in enumerate(z) if c == '#'}


def check_square(x, y, x2, y2, puzzle):
  dist = x2-x
  corners = {(x, y+dist), (x+dist, y+dist)}
  return corners.issubset(puzzle)


def check_rotated_square(x, y, x2, y2, puzzle):
  dx, dy = x2-x, y2-y
  corners = {(x-dy, y+dx), (x2-dy, y2+dx)}
  return corners.issubset(puzzle)


def solve(puzzle):
  part1 = part2 = 0
  
  for x, y in puzzle:
    for x2, y2 in puzzle:
      if y != y2 or x2 <= x: continue
      part1 += check_square(x, y, x2, y2, puzzle)
    for x2, y2 in puzzle:
      if x2 <= x or y2 <= y: continue
      part2 += check_rotated_square(x, y, x2, y2, puzzle)

  return part1, part1+part2


time_start = time.perf_counter()
print(f'Solution: {solve(load("day03.txt"))}')
print(f'Solved in {time.perf_counter() - time_start:.5f} Sec.')
