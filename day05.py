import time

def load(file):
  with open(file) as f:
    return [b.strip('[]') for b in f.read().split()]


def press_button(button, number):
  f = button[0]
  if f == '*': return number * int(button[1])
  if f == '/': return number // int(button[1])
  if f == 'o': return int(oct(number)[2:])
  if f == 'b': return number // 10
  if '->' in button:
    a,b = button.split('->')
    return int(str(number).replace(a,b))
  return number * 10 + int(f)


def sum_display_numbers(puzzle, max_buttons):
  numbers = set()
  queue = [(0,0)]
  while queue:
    old_number, pressed = queue.pop()
    if pressed >= max_buttons: continue
    for button in puzzle:
      new_number = press_button(button, old_number)
      if new_number in numbers: continue
      if new_number >= 10_000: continue
      numbers.add(new_number)
      queue.append((new_number, pressed +1))
  return sum(numbers)    
    

def solve(puzzle):
  part1 = sum_display_numbers(puzzle, 3)
  part2 = sum_display_numbers(puzzle, 100_000)
  return part1, part2


time_start = time.perf_counter()
print(f'Solution: {solve(load("day05.txt"))}')
print(f'Solved in {time.perf_counter() - time_start:.5f} Sec.')
