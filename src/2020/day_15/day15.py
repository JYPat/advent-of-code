from util.util import get_path, clock

with open(get_path(), "r", encoding="utf-8") as f:
    block = f.read().rstrip()


@clock
def faster():
    inputs = block.split(",")
    history = {int(key): i + 1 for i, key in enumerate(inputs)}

    last_spoken = int(inputs[-1])
    for i in range(len(inputs), 30000000):
        new_number = i - history.get(last_spoken, i)
        history[last_spoken] = i + 1
        last_spoken = new_number

    print(last_spoken)


faster()
