def main(most_common=True):
  with open("1/input") as f:
    t = {}
    for line in f:
      l = line.replace("\n", "")
      if l in t:
        t[l] += 1
      else:
        t[l] = 1
    res = 1
    for nbr in sorted(t.items(), key=lambda x: x[1], reverse=most_common)[:3]:
      res *= int(nbr[0])
    return res

print(main(), main(False))