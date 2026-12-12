import time
import collections


def load(file):
  graph = collections.defaultdict(set)
  with open(file) as f:
    for row in f.read().split('\n'):
      a, bs = row.split('-')
      for b in bs.split(','):
        graph[a].add(b)
        graph[b].add(a)
  return graph


def get_dist(start, puzzle):
  queue, dist = [(start, 0)], {start: 0}
  while queue:
    node, d = queue.pop(0)
    for new in puzzle[node]:
      if new in dist: continue
      queue.append((new, d+1))
      dist[new] = d+1
  return dist


def find_coordinate(x, y, ref, unknown):
  # corner order must be [UpRight, DownRight, DownLeft, UpLeft]
  dx = ((ref[1] - ref[2]) - (unknown[1] - unknown[2])) // 2
  dy = ((unknown[0] - unknown[1]) - (ref[0] - ref[1])) // 2
  return x+dx, y+dy


def solve(puzzle):
  def g4(x): return [d[x] for d in dist]
  corners = [c for c, conn in puzzle.items() if len(conn) == 2]
  dist = [get_dist(c, puzzle) for c in corners]
  part1 = min(puzzle, key=lambda node: len(set(g4(node))))
  part2 = find_coordinate(47, 30, g4('1'), g4('2026'))
  return part1, part2


time_start = time.perf_counter()
print(f'Solution: {solve(load("day06.txt"))}')
print(f'Solved in {time.perf_counter() - time_start:.5f} Sec.')
