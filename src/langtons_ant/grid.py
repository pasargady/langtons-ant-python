from enum import Enum
from .error_handling import InvalidBoardCell

    
class CellColor(Enum):
    WHITE = False
    BLACK = True
    
    def flip(self):
        return CellColor.BLACK if self == CellColor.WHITE else CellColor.WHITE
    

class Grid:
    def __init__(self, grid_size:int=11):
        if grid_size <= 0 or grid_size % 2 == 0:
            raise ValueError("grid_size must be a positive odd integer.")
        self.grid_size = grid_size
        self.span = grid_size // 2
        self.grid = [[CellColor.WHITE for _ in range(grid_size)] for _ in range(grid_size)]

    def _get_grid_index(self, cord: tuple[int, int]) -> tuple[int, int]:
        x, y = cord
        return x + self.span, y + self.span
    
    def _error_check(self, cord: tuple[int, int]) -> None:
        x, y = self._get_grid_index(cord)
        if x < 0 or y < 0 or x >= self.grid_size or y >= self.grid_size:
            raise InvalidBoardCell(cord, self.grid_size)
    
    def flip_color(self, cord: tuple[int, int]) -> None:
        self._error_check(cord)
        x, y = self._get_grid_index(cord)
        self.grid[x][y] = self.grid[x][y].flip()

    def get_color(self, cord: tuple[int, int]) -> CellColor:
        self._error_check(cord)
        x, y = self._get_grid_index(cord)
        return self.grid[x][y]
    
    # def _error_check(self, cord):
    #     x, y = self._get_grid_index(cord)
    #     if self.is_inside((x, y)):
    #         raise InvalidBoardCell(cord)
    
    # def is_inside(self, pos):
    #     x, y = pos
    #     return True if x < 0 or y < 0 or x >= self.grid_size or y >= self.grid_size else False
    