from util.util import get_path, clock
import re
from itertools import count, product

with open(get_path(), "r", encoding="utf-8") as f:
    block = [
        [line for line in chunk.split("\n") if line]
        for chunk in f.read().split("mask = ")
        if chunk
    ]


def complete_mask(mask, number):
    number = f"{format(int(number), "036b")}"
    complete = []
    for mask_char, char in zip(mask, number):
        if mask_char == "X":
            complete.append(char)
            continue
        complete.append(mask_char)

    return int("".join(complete), 2)


def get_addresses(mask, address):
    number = f"{int(address):036b}"
    final = []

    for mask_char, char in zip(mask, number):
        if mask_char == "0":
            final.append(char)
        elif mask_char == "1":
            final.append("1")
        elif mask_char == "X":
            final.append("X")
    final_str = "".join(final)

    cucumber = list(product(["1", "0"], repeat=final_str.count("X")))
    countdown = []
    for salads in cucumber:
        tomatoes = iter(salads)
        lettuce = re.sub(r"X", lambda _: next(tomatoes), final_str)
        countdown.append(int(lettuce, 2))

    return countdown


memory: dict[int, int] = {}


def part_one():
    for program in block:
        mask = program[0]
        for instruction in program[1:]:
            numbers = re.findall(r"\d+", instruction)
            memory[int(numbers[0])] = complete_mask(mask, numbers[1])

    print(f"Part 1: {sum(value for value in memory.values())}")


@clock
def part_two():
    for program in block:
        mask = program[0]
        for instruction in program[1:]:
            pair = re.findall(r"\d+", instruction)
            addresses = get_addresses(mask, pair[0])
            for address in addresses:
                memory[address] = int(pair[1])

    print(f"Part 2: {sum(value for value in memory.values())}")


part_two()
