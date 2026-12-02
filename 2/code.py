PATTERN = open("2/pattern").read()

def increment(distance, index):
  distance += 1
  index += 1
  if index >= len(PATTERN):
    index = 0
  return distance, index

def first():
  distance = 0
  index = 0
  with open("2/input") as f:
    order = f.read()
    for char_input in order:
      distance, index = increment(distance, index)
      char_pattern = PATTERN[index]
      while char_pattern != char_input:
        distance, index = increment(distance, index)
        char_pattern = PATTERN[index]
        
  return distance

JUMP_LENGTH = {
  "r": [(6, "r"), (5, "v"), (4, "b"), (3, "g"), (2, "y"), (1, "o")],
  "v": [(1, "r"), (6, "v"), (5, "b"), (4, "g"), (3, "y"), (2, "o")],
  "b": [(2, "r"), (1, "v"), (6, "b"), (5, "g"), (4, "y"), (3, "o")],
  "g": [(3, "r"), (2, "v"), (1, "b"), (6, "g"), (5, "y"), (4, "o")],
  "y": [(4, "r"), (3, "v"), (2, "b"), (1, "g"), (6, "y"), (5, "o")],
  "o": [(5, "r"), (4, "v"), (3, "b"), (2, "g"), (1, "y"), (6, "o")]
}

def find_max(jumps, index):
  return sorted(list(filter(lambda x: x[1] in list(dict.fromkeys(jumps)), JUMP_LENGTH[PATTERN[index]])), reverse=True)[0]

def second():
  distance = 0
  index = 0
  with open("2/input") as f:
    jumps = list(f.read())
    while len(jumps) > 0:
      distance_max, char_input = find_max(jumps, index)
      jumps.remove(char_input)
      distance += distance_max
      index += distance_max
      if index >= len(PATTERN):
        index -= len(PATTERN)
        
  return distance


print(first())
print(second())