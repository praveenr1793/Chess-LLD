from models.helpers.pair import Pair


# In a game of chess a cell may or may not contain a piece
class Cell:

    def __init__(self, x: int, y: str):
        self._position = Pair(x, y)
        self._piece = None

    def get_piece(self):
        return self._piece

    def set_piece(self, piece) -> None:
        self._piece = piece

    def has_piece(self) -> bool:
        return self._piece is not None

    def remove_piece(self) -> None:
        self._piece = None

    def get_position(self) -> Pair:
        return self._position

    def get_x(self) -> int:
        return self._position.get_x()

    def get_y(self) -> str:
        return self._position.get_y()

    def get_vertical_distance(self, cell: "Cell") -> int:
        return abs(ord(self.get_y()) - ord(cell.get_y()))

    def get_horizontal_distance(self, cell: "Cell") -> int:
        return abs(self.get_x() - cell.get_x())
