from collections import defaultdict

from util.util import get_path

with open(get_path(), "r", encoding="utf-8") as f:
    block = f.read().rstrip()

inputs = block.split(",")
last_said: dict[int, list[int]] = defaultdict(list)


prev_number = 0
for i in range(30000000):
    if i < len(inputs):
        prev_number = int(inputs[i])
        last_said[prev_number].append(i + 1)
        continue

    if len(last_said[prev_number]) == 2:
        old, new = last_said[prev_number][-2], last_said[prev_number][-1]
        new_number = (new - old) if (new - old) > 0 else 1
    else:
        new_number = 0

    if len(last_said[new_number]) == 2:
        holdem = last_said[new_number]
        holdem[0] = holdem[1]
        holdem[1] = i + 1
    else:
        last_said[new_number].append(i + 1)
    prev_number = new_number

print(prev_number)
