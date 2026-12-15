import time

def load(file):
  with open(file) as f:
    seed, *ranges = [row.split()[-1] for row in f.readlines()]
  return seed, map(int, ranges)  


def get_password(seed, begin, lenght):
  l = len(seed)
  password = ''
  for pos in range(begin, begin+lenght):
    while pos > l:
      pos -= l
      c = round((2*pos) ** 0.5)
      pos = c * (c + 1) // 2 - pos + c
    password += seed[pos-1]
  return password    


def solve(puzzle):
  seed, (begin, lenght) = puzzle
  part1 = get_password(seed, begin, lenght)
  part2 = get_password(seed, begin+10**14, lenght)
  return part1, part2


time_start = time.perf_counter()
print(f'Solution: {solve(load("day08.txt"))}')
print(f'Solved in {time.perf_counter() - time_start:.5f} Sec.')
