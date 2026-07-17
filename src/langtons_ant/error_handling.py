class InvalidBoardCell(Exception):
    def __init__(self, cord: tuple[int, int], grid_size: int) -> None:
        x, y = cord
        span = grid_size // 2
        translated_coordinate = (x + span, y + span)
        super().__init__(f"The cell {cord} that poin to {translated_coordinate} isn't inside the board which is {grid_size}by{grid_size}.")