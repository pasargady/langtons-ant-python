from .direction import Direction

class Ant:
    def __init__(self):
        self._location = (0, 0)
        self._direction = Direction.NORTH
    
    def turn_left(self):
        self._direction = self._direction.turn_left()

    def turn_right(self):
        self._direction = self._direction.turn_right()

    def move(self):
        self._location = tuple((
            self._location[0] + self._direction.value[0],
            self._location[1] + self._direction.value[1]))
    
    @property
    def position(self):
        return self._location
