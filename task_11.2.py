input = "5178527 8525 22 376299 3 69312 0 275"


stones = [int(s) for s in input.split(' ')]


CACHE = {}

def dumb_cache(func):
    def wrap(*args):
        key = tuple(args)
        if key not in CACHE:
            CACHE[key] = func(*args)
        return CACHE[key]
    return wrap


def get_new_stones(stone: int) -> list[int]:
    if stone == 0:
        return [1]
    digits = len(str(stone))
    if digits % 2 == 0:
        return [int(str(stone)[:digits//2]), int(str(stone)[digits//2:])]
    return [stone * 2024]


@dumb_cache
def calculate_stones_after(stone: int, blinks: int) -> int:
    if blinks == 0:
        return 1
    new_stones =  get_new_stones(stone)
    d = {s: new_stones.count(s) for s in new_stones}
    total = 0
    for s, c in d.items():
        total += c * calculate_stones_after(s, blinks - 1)
    return total

blinks = 75
total_stones = 0
for s in stones:
    total_stones += calculate_stones_after(s, blinks)

print(total_stones)

