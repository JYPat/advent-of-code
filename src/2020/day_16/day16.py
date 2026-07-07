from util.util import get_path
import re

with open(get_path(), "r", encoding="utf-8") as f:
    blocks = f.read().split("\n\n")


def part_one():
    # extract valid numbers from field details
    field_details = blocks[0]
    pattern = re.compile(r"\d+\-\d+")
    valid_ranges = pattern.findall(field_details)
    valid_numbers = set()
    for num_range in valid_ranges:
        begin, end = map(int, num_range.split("-"))
        valid_numbers.update([i for i in range(begin, end + 1)])

    # check neighbours ONLY for matches, then stores
    neighbours = blocks[2]
    pattern = re.compile(r"\d+")
    all_numbers = pattern.findall(neighbours)

    ## part one stuff
    ## sum invalid numbers
    result = 0
    all_numbers = map(int, all_numbers)
    for number in all_numbers:
        if number not in valid_numbers:
            result += int(number)

    print(result)


def part_two():
    # extract valid numbers from field details
    field_details = blocks[0]
    pattern = re.compile(r"\d+\-\d+")
    valid_ranges = pattern.findall(field_details)
    valid_numbers = set()
    for num_range in valid_ranges:
        begin, end = map(int, num_range.split("-"))
        valid_numbers.update([i for i in range(begin, end + 1)])

    # check neighbours ONLY for matches, then stores
    neighbours = blocks[2]
    pattern = re.compile(r"\d+")
    all_numbers = pattern.findall(neighbours)


part_one()
