import time, collections, math

def load(file):
  with open(file) as f:
    return list(map(int,f.readlines()))


def solve(puzzle):
  ids = [id for id,n in collections.Counter(puzzle).most_common()]
  return math.prod(ids[:3]), math.prod(ids[-3:])
  


time_start = time.perf_counter()
print(f'Solution: {solve(load("day01.txt"))}')
print(f'Solved in {time.perf_counter() - time_start:.5f} Sec.')
