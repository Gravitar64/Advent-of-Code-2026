import time
import collections


def load(file):
  grid = collections.defaultdict(set)
  with open(file) as f:
    for row in f.readlines():
      a, bs = row.split('-')
      for b in bs.strip().split(','):
        grid[a].add(b)
        grid[b].add(a)
  return grid


def get_dist(start, puzzle):
  queue, distances = [(start, 0)], {start: 0}
  while queue:
    light, dist = queue.pop(0)
    for new in puzzle[light]:
      if new in distances:
        continue
      queue.append((new, dist+1))
      distances[new] = dist+1
  return distances


def find_coordinates(id, x, y, distances):
  dist_id = [c[id] for c in distances]
  dist_targ = [c['2026'] for c in distances]
  # corner order must be [UpRight, DownRight, DownLeft, UpLeft]
  dx = ((dist_id[1] - dist_id[2]) - (dist_targ[1] - dist_targ[2])) // 2
  dy = ((dist_targ[0] - dist_targ[1]) - (dist_id[0] - dist_id[1])) // 2
  return x+dx, y+dy


def solve(puzzle):
  corners = [c for c, conn in puzzle.items() if len(conn) == 2]
  distances = [get_dist(c, puzzle) for c in corners]
  part1 = min(puzzle, key=lambda light: len(
      {dist[light] for dist in distances}))
  part2 = find_coordinates('1', 47, 30, distances)
  return part1, part2


time_start = time.perf_counter()
print(f'Solution: {solve(load("day06.txt"))}')
print(f'Solved in {time.perf_counter() - time_start:.5f} Sec.')
