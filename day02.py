import time

def load(file):
  with open(file) as f:
    return f.read().strip()


def max_distance(puzzle):
  wp = set(puzzle)
  pos = distance = 0
  while wp:
    max_dist = max([w - pos if w > pos else w+6-pos for w in wp])
    pos = (pos + max_dist) % 6
    distance += max_dist + (puzzle.count(pos)-1)*6
    wp.remove(pos)
  return distance  


def solve(puzzle):
  puzzle = [0]+['roygbv'.index(c) for c in puzzle]
  part1 = sum([b-a if b > a else b+6-a for a,b in zip(puzzle, puzzle[1:])])
  part2 = max_distance(puzzle[1:])
  return part1, part2


time_start = time.perf_counter()
print(f'Solution: {solve(load("day02.txt"))}')
print(f'Solved in {time.perf_counter() - time_start:.5f} Sec.')
