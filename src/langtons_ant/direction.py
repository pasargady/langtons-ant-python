from __future__ import annotations
from enum import Enum


class Direction(Enum):
    NORTH = (0, -1)
    EAST =  (1, 0)
    SOUTH = (0, 1)
    WEST =  (-1, 0)

    def turn_left(self) -> Direction:
        dx, dy = self.value
        return Direction((dy, -dx))
        

    def turn_right(self) -> Direction:
        dx, dy = self.value
        return Direction((-dy, dx))

    def movement_vector(self) -> tuple:
        return self.value

