import numpy as np

def check_square(i, j, matrix, step):
  return all([matrix[i + step][j] == "#", matrix[i, j + step] == "#", matrix[i + step, j + step] == "#"])

def find_squares(i, j, matrix):
  step = 1
  squares = 0
  while i + step < len(matrix) and j + step < len(matrix[i]):
    if check_square(i, j, matrix, step):
      squares += 1
    step += 1
  return squares

def first():
  squares = 0
  with open("3/input") as f:
    matrix = np.array([list(x) for x in f.read().split("\n")])
    for i in range(len(matrix)):
      for j in range(len(matrix[i])):
        if matrix[i][j] == "#":
          squares += find_squares(i, j, matrix)
          
  return squares

def find_squares_second(i, j, matrix):
  x = 1
  squares = 0
  squares += find_squares(i, j, matrix)
  if j == 0:
    return squares
  while j + x < len(matrix):
    for step in range(1, j + 1):
      if i + step + x >= len(matrix):
        break
      if matrix[i + step][j + x] == "#":
        squares += 1 if all([matrix[i + step + x][j + x - step] == "#", matrix[i + x][j - step] == "#"]) else 0
    
    x += 1    
  return squares


def second():
  squares = 0
  with open("3/input") as f:
    matrix = np.array([list(x) for x in f.read().split("\n")])
    for i in range(len(matrix)):
      for j in range(len(matrix[i])):
        if matrix[i][j] == "#":
          squares += find_squares_second(i, j, matrix)
          
  return squares
    
print(first())
print(second())