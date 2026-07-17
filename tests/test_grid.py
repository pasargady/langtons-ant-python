from langtons_ant.grid import Grid, CellColor
from langtons_ant.error_handling import InvalidBoardCell
from random import randint
import pytest


def random_cell_generator(size):
    min_size = -(size // 2) + 1
    max_size = size // 2
    return (randint(min_size, max_size), randint(min_size, max_size))

def full_grid_generator(size):
    min_size = -(size // 2) + 1
    max_size = size // 2
    return [(i, j) for i in range(min_size, max_size) for j in range(min_size, max_size)]

def id_test_case(val):
    if isinstance(val, tuple):
        return val[0]
    elif isinstance(val, CellColor):
        return val.name
    else:
        raise ValueError(f"value type problem in test case id, value:{val}, type:{type(val)}")

size = 11
test_number = 100
full_grid_size = size ** 2
random_cell = random_cell_generator(size)
full_grid_coord = full_grid_generator(size)

values0 = [[full_grid_coord[i], CellColor.WHITE] for i in range(len(full_grid_coord))]
values1 = [[random_cell_generator(size), CellColor.WHITE] for _ in range(test_number)]
values2 = [[random_cell_generator(size), CellColor.BLACK] for _ in range(test_number)]


@pytest.mark.parametrize("cell_coord,expected", values0, ids=id_test_case)
def test_grid_color_full_check(cell_coord, expected):
    grid = Grid(size)
    assert grid.get_color(cell_coord) == expected

@pytest.mark.parametrize("cell_coord,expected", values1, ids=id_test_case)
def test_grid_color_random_check(cell_coord, expected):
    grid = Grid(size)
    assert grid.get_color(cell_coord) == expected

@pytest.mark.parametrize("cell_coord,expected", values2, ids=id_test_case)
def test_grid_color_flip_random_check(cell_coord, expected):
    grid = Grid(size)
    grid.flip_color(cell_coord)
    assert grid.get_color(cell_coord) == expected

@pytest.mark.parametrize("cell_coord,expected", values1, ids=id_test_case)
def test_grid_color_2_flip_random_check(cell_coord, expected):
    grid = Grid(size)
    grid.flip_color(cell_coord)
    grid.flip_color(cell_coord)
    assert grid.get_color(cell_coord) == expected
    
def test_grid_error_check():
    grid = Grid(size)
    with pytest.raises(InvalidBoardCell):
        grid.get_color((size, size))
