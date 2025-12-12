from __future__ import annotations
from typing import Callable, TypeVar


class Point:
    def __init__(self, row_id: int, column_id: int):
        self.row_id = row_id
        self.column_id = column_id
        self.hash = hash((row_id, column_id))

    def __hash__(self):
        return self.hash

    def __eq__(self, other) -> bool:
        return self.hash == other.hash

    def __add__(self, other: Point) -> Point:
        return Point(self.row_id + other.row_id, self.column_id + other.column_id)

    def __sub__(self, other: Point) -> Point:
        return Point(self.row_id - other.row_id, self.column_id - other.column_id)

    def __neg__(self) -> Point:
        return Point(-self.row_id, -self.column_id)

    def __repr__(self) -> str:
        return f"Point({self.row_id}, {self.column_id})"


class _FieldIterator:
    def __init__(self, field: Field):
        self.row_id = 0
        self.column_id = 0
        self.field = field
        self._generator = self._iterate_2d_array()

    def _iterate_2d_array(self):
        for row_id in range(self.field.height):
            for column_id in range(self.field.width):
                yield Point(row_id, column_id)

    def __next__(self) -> Point:
        return next(self._generator)


T = TypeVar("T")


RIGHT = Point(0, 1)
LEFT = Point(0, -1)
UP = Point(-1, 0)
DOWN = Point(1, 0)
DIRECTIONS = [RIGHT, DOWN, LEFT, UP]
DIRECTION_CHARS = {RIGHT: '>', LEFT: '<', UP: '^', DOWN: 'v'}


class Field:
    def __init__(self, lines: list[list[T]]):
        self.lines = lines
        self.width = len(lines[0])
        self.height = len(lines)

    @property
    def rows(self) -> list[list[Point]]:
        return [[Point(row_id, column_id) for column_id in range(len(self.lines[0]))]for row_id in range(len(self.lines))]  

    @property
    def columns(self) -> list[list[Point]]:
        return [[Point(row_id, column_id) for row_id in range(len(self.lines))] for column_id in range(len(self.lines[0]))]

    def __getitem__(self, point: Point):
        return self.lines[point.row_id][point.column_id]

    def __setitem__(self, point: Point, value):
        self.lines[point.row_id][point.column_id] = value

    def __iter__(self):
        return _FieldIterator(self)

    def __contains__(self, point: Point) -> bool:
        return (point.row_id >= 0 and point.row_id < self.height) and (point.column_id >= 0 and point.column_id < self.width)

    def is_in_field(self, point: Point) -> bool:
        if point.row_id < 0 or point.column_id < 0:
            return False
        if point.row_id >= len(self.lines):
            return False
        if point.column_id >= len(self.lines[0]):
            return False
        return True

    def __str__(self) -> str:
        return "\n".join(str(r) for r in self.rows)
    
    def draw(self, point_function: Callable[[Point], str] | None = None, footer_value: str | None = None) -> None:
        if point_function is None:
            point_function = lambda p: self[p]  # type: ignore
        print("\033[?1049l\033[23;0;0t", end="")
        print("\033[?1049h\033[22;0;0t\033[0;0H", end="")
        for row in self.rows:
            print(''.join(point_function(p) for p in row))  # type: ignore
        if footer_value:
            print(footer_value)
        command = input()
        if command == 'd':
            breakpoint()
