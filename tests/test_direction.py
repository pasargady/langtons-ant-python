from langtons_ant.direction import Direction


    
def test_turnleft():
    assert Direction.NORTH.turn_left() == Direction.WEST

def test_turnright():
    assert Direction.NORTH.turn_right() == Direction.EAST
    
def test_fullturn():
    current_direction = Direction.NORTH
    for i in range(4):
        current_direction = current_direction.turn_left()
    assert current_direction == Direction.NORTH

def test_movement_vector():
    north = Direction.NORTH
    assert (0, -1) == north.movement_vector()