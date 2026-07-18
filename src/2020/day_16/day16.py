from util.util import get_path
import re

with open(get_path(), "r", encoding="utf-8") as f:
    blocks = f.read().split("\n\n")


def part_one() -> list[int]:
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

    ## sum invalid numbers
    # modified part one
    across = len(pattern.findall(blocks[1]))
    invalid_rows = []
    all_numbers = map(int, all_numbers)
    for i, number in enumerate(all_numbers):
        if number not in valid_numbers:
            invalid_rows.append(i // across)

    return invalid_rows


def part_two(invalid_rows: list[int]):
    # extract valid numbers from field details
    field_ranges = []
    field_details = blocks[0].rsplit("\n")
    pattern = re.compile(r"\d+\-\d+")
    for field in field_details:
        field_range = set()
        valid_range = pattern.findall(field)
        for num_range in valid_range:
            begin, end = map(int, num_range.split("-"))
            field_range.update([i for i in range(begin, end + 1)])
        field_ranges.append(field_range)

    # make sure parallel
    pattern = re.compile(r"\d+")
    our_tickets = pattern.findall(blocks[1])

    neighbours = blocks[2]
    neighbour_tickets = pattern.findall(neighbours)

    neighbour_count = len(neighbour_tickets) // len(our_tickets)
    ticket_ranges = []
    for i in range(len(our_tickets)):
        ticket_range = set()
        for j in range(neighbour_count):
            if j in invalid_rows:
                continue
            specific_neighbour = int(neighbour_tickets[i + j * len(our_tickets)])
            ticket_range.add(specific_neighbour)
        ticket_range.add(int(our_tickets[i]))
        ticket_ranges.append(ticket_range)

    candidates = [set() for _ in range(len(field_ranges))]
    for i, field in enumerate(field_ranges):
        for j in range(len(ticket_ranges)):
            if ticket_ranges[j] <= field:
                candidates[i].add(j)

    resolved = {}
    while len(resolved) < len(candidates):
        for field_index, position_set in enumerate(candidates):
            if field_index in resolved:
                continue
            if len(position_set) == 1:
                position = next(iter(position_set))
                resolved[field_index] = position
                for other_index, other_set in enumerate(candidates):
                    if other_index != field_index:
                        other_set.discard(position)
                break

    result = [0 for _ in range(len(resolved))]
    for value, index in resolved.items():
        result[index] = value

    accumulation = 1
    for i in range(6):
        index = result.index(i)
        accumulation *= int(our_tickets[index])

    print(accumulation)


part_two(part_one())
