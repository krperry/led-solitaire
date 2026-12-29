"""The rules of Grandstand's Electronic Solitaire, a peg game of lights.

29 of 30 lights are on. A light jumps over a neighbour into a hole, and the
neighbour goes out. This file knows nothing about sound or pictures.
"""
import random

from engine import TICK
from players import OVER, Turns

COLUMNS, ROWS = "ABCDEF", "12345"
AMATEUR, PROFESSIONAL, NO_CLOCK = "amateur", "professional", "off"
UNITS = {AMATEUR: 8.0, PROFESSIONAL: 4.0, NO_CLOCK: 0.0}
WAYS = {"up": (0, -1), "up right": (1, -1), "right": (1, 0),
        "down right": (1, 1), "down": (0, 1), "down left": (-1, 1),
        "left": (-1, 0), "up left": (-1, -1)}
MOST_TIME = 99
Place = tuple[int, int]


def place_name(place: Place) -> str:
    return f"{COLUMNS[place[0]]}{ROWS[place[1]]}"


def after(place: Place, way: str, steps: int = 1) -> Place:
    dx, dy = WAYS[way]
    return place[0] + dx * steps, place[1] + dy * steps


def everywhere() -> list[Place]:
    return [(x, y) for y in range(len(ROWS)) for x in range(len(COLUMNS))]


class PegGame(Turns):
    """States: play, jump while a light moves, and over."""

    def __init__(self, seed: int = 0, clock: str = AMATEUR) -> None:
        super().__init__(0.4)
        hole = random.Random(seed).choice(everywhere())
        self.dots = {place for place in everywhere() if place != hole}
        self.unit = UNITS[clock]
        self.time, self.passed = 0, 0.0
        self.column: int | None = None
        self.row: int | None = None
        self.jump: tuple[Place, Place, Place] | None = None
        self.last: tuple | None = None
        self.jumps = 0

    @property
    def chosen(self) -> Place | None:
        if self.column is None or self.row is None:
            return None
        return self.column, self.row

    def ways(self, place: Place) -> list[str]:
        """Where this light can jump."""
        return [way for way in WAYS if place in self.dots
                and after(place, way) in self.dots
                and after(place, way, 2) in set(everywhere()) - self.dots]

    def all_moves(self) -> dict[Place, list[str]]:
        return {place: ways for place in everywhere()
                if (ways := self.ways(place))}

    # ---- the buttons -----------------------------------------------------
    def letter(self, column: int) -> None:
        self.pick(column, self.row if self.chosen is None else None)

    def number(self, row: int) -> None:
        self.pick(self.column if self.chosen is None else None, row)

    def pick(self, column: int | None, row: int | None) -> None:
        if self.state != "play":
            return
        self.column, self.row = column, row
        place = self.chosen
        if place is None:
            self.tell("half", column, row)
        elif place in self.dots:
            self.tell("chosen", place)
        else:
            self.column = self.row = None
            self.tell("error", "hole", place)

    def go(self, way: str) -> bool:
        place = self.chosen
        if self.state != "play" or place is None:
            self.tell("error", "choose first", None)
            return False
        if way not in self.ways(place):
            self.tell("error", "no jump", place)
            return False
        self.jump = place, after(place, way), after(place, way, 2)
        self.state = "jump"
        self.later()
        return True

    # ---- time ------------------------------------------------------------
    def tick(self) -> None:
        super().tick()
        if self.state == OVER or not self.unit:
            return
        self.passed += TICK
        if self.passed >= self.unit - 1e-9:
            self.passed = 0.0
            self.time += 1
            self.tell("time", self.time)
            if self.time >= MOST_TIME:
                self.state, self.wait = OVER, 0.0
                self.tell("game over", len(self.dots), "time")

    def step(self) -> None:
        """The light has landed."""
        start, over, end = self.jump
        self.dots -= {start, over}
        self.dots.add(end)
        self.last, self.jump = self.jump, None
        self.column = self.row = None
        self.jumps += 1
        self.state = "play"
        self.tell("jumped", start, over, end, len(self.dots))
        if len(self.dots) == 1:
            self.state = OVER
            self.tell("game over", 1, "win")
        elif not self.all_moves():
            self.state = OVER
            self.tell("game over", len(self.dots), "stuck")
