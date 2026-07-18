from langtons_ant.ant import Ant
# from langtons_ant.direction import Direction

def test_ant_init():
    ant1 = Ant()
    assert ant1.position == (0,0)

def test_move_north():
    tony = Ant()
    tony.move()
    assert tony.position == (0, -1)

def test_turn_left():
    tony = Ant()
    tony.turn_left()
    tony.move()
    assert tony.position == (-1, 0)

def test_turn_right():
    tony = Ant()
    tony.turn_right()
    tony.move()
    assert tony.position == (1, 0)
    
def test_turn_left_4times():
    tony = Ant()
    tony.turn_left()
    tony.turn_left()
    tony.turn_left()
    tony.turn_left()
    tony.move()
    assert tony.position == (0, -1)

def test_turn_right_4times():
    tony = Ant()
    tony.turn_right()
    tony.turn_right()
    tony.turn_right()
    tony.turn_right()
    tony.move()
    assert tony.position == (0, -1)
    
def test_square_path():
    tony = Ant()
    tony.move()
    tony.turn_left()
    tony.move()
    tony.turn_left()
    tony.move()
    tony.turn_left()
    tony.move()
    assert tony.position == (0, 0)    
    