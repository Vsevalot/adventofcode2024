input = "5178527 8525 22 376299 3 69312 0 275"


stones = [int(s) for s in input.split(' ')]


def get_new_stones(stone: int) -> list[int]:
    if stone == 0:
        return [1]
    digits = len(str(stone))
    if digits % 2 == 0:
        return [int(str(stone)[:digits//2]), int(str(stone)[digits//2:])]
    return [stone * 2024]


blinks = 25
unique_stones = set(stones)
import time

for _ in range(blinks):
    start = time.time()
    new_stones = []
    for s in stones:
        new_stones += get_new_stones(s)
    stones = new_stones
    print(f"Iteration {_} took {time.time() - start:.2f} seconds")

print(len(stones))

