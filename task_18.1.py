from functools import partial
from field import Field, Point, RIGHT, DIRECTIONS

input = """5,4
4,2
4,5
3,0
2,1
6,3
2,4
1,5
0,6
3,3
2,6
5,1
1,2
5,5
2,5
6,5
1,4
0,4
6,4
1,1
6,1
1,0
0,5
1,6
2,0"""



WIDTH = 7
HEIGHT = 7
f = Field([list('.' * WIDTH) for _ in range(HEIGHT)])
walls = [Point(int(column_id), int(row_id)) for row_id, column_id in [line.split(',') for line in input.split('\n')]]

class Path:
    def __init__(self, points: list[Point], direction: Point, cost):
        self.points = [p for p in points]
        self.direction = direction
        self.move_cost = 1
        self.rotation_cost = 0
        self.cost = cost

    def add_point(self, point: Point) -> None:
        direction = point - self.points[-1]
        if direction != self.direction:
            if direction == -self.direction:
                self.cost += 2 *self.rotation_cost
            else:
                self.cost += self.rotation_cost
            self.direction = direction
        self.points.append(point)
        self.cost += self.move_cost

    def __contains__(self, point: Point) -> bool:
        return point in self.points

    def __len__(self) -> int:
        return len(self.points)


class Maze:
    def __init__(
            self,
            field: Field,
            wall_char: str = '#',
            empty_char: str = '.',
            ):
        self.field = field
        self.start_direction = RIGHT
        self.wall_char = wall_char
        self.empty_char = empty_char
        self.visited_points = {}
        self.best_paths = []

        self.start_point = Point(0, 0)
        self.end_point = Point(69, 69)

    def _pop_cheapest_path(self, paths: list[Path]) -> Path:
        min_i = -1
        min_cost = float("inf")
        for i in range(len(paths)):
            if paths[i].cost < min_cost:
                min_i = i
                min_cost = paths[i].cost
        return paths.pop(min_i)

    def apply_wall(self, wall: Point) -> None:
        self.field[wall] = self.wall_char

    def _point_to_char_function(self, point: Point, path: Path):
        RED = "\033[31m"
        # ANSI escape code to reset color
        RESET = "\033[0m"
        widht = 1
        char: str = self.field[point]
        if char == self.wall_char:
            return char * widht

        if point in self.visited_points:
            start = RED if point in path else ''
            end = RESET if point in path else ''
            return f"{start}*{end}"
            return f"{start}{self.visited_points[point]: {widht}}{end}"

        if char == self.empty_char:
            return char * widht
        raise ValueError

    def _get_new_path(self, path: Path, direction: Point) -> Path | None:
        new_path = Path(path.points, path.direction, path.cost)

        next_point = new_path.points[-1] + direction

        if self.field[next_point] == self.wall_char:
            return None
        if next_point in new_path:
            return None
        
        new_path.add_point(next_point)
        if next_point in self.visited_points and self.visited_points[next_point] < new_path.cost - 1000:
            return None
        
        self.visited_points[next_point] = new_path.cost
        if next_point == self.end_point:
            raise ValueError
        return new_path

    def get_shortest_path_score(self, debug: bool = False) -> int:
        paths = [Path([self.start_point], self.start_direction, cost=0)]
        while paths:
            cheapest_path = self._pop_cheapest_path(paths)
            if debug:
                self.field.draw(partial(self._point_to_char_function, path=cheapest_path), f"Score :{cheapest_path.cost}")
            for d in DIRECTIONS:
                try:
                    new_path = self._get_new_path(cheapest_path, d)
                except ValueError:
                    return len(cheapest_path) + 1
                if new_path:
                    paths.append(new_path)
        raise ValueError
    
m = Maze(field=f)
for w in walls[:12]:
    m.apply_wall(w)

print(m.get_shortest_path_score())
