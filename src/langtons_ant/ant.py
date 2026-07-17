from .direction import Direction

class Ant:
    def __init__(self):
        self.location = (0, 0)
        self.direction = Direction.NORTH

    def walk(self):
        pass




if __name__ == '__main__':
    antony = Ant()
    antony.walk()