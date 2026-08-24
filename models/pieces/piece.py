from abc import ABC

from models.helpers.color import Color
from models.helpers.direction import Direction


class Piece(ABC):

    def __init__(self, name, color, symbol: str):
        self.killed = False
        self._piece_name = name
        self._color = color
        self._moves_done = []
        self._piece_symbol = symbol
        self.movement_strategies = []

    def get_piece_name(self):
        return self._piece_name

    def is_moving_for_first_time(self) -> bool:
        return len(self._moves_done) == 0

    def get_color(self):
        return self._color

    def get_color_symbol(self) -> str:
        return "B" if self.get_color() == Color.BLACK else "W"

    def get_piece_symbol(self) -> str:
        return self._piece_symbol

    def is_killed(self) -> bool:
        return self.killed

    def set_killed(self, killed: bool) -> None:
        self.killed = killed

    def make_move(self, starting_cell, ending_cell, board) -> None:
        # 1. We should remove the piece from the current cell
        current_piece = starting_cell.get_piece()
        starting_cell.remove_piece()

        # 2. We should add the piece to the ending cell and if there was a piece on the ending cell we should kill it
        if ending_cell.get_piece() is not None:
            ending_piece = ending_cell.get_piece()
            ending_piece.set_killed(True)
        ending_cell.set_piece(current_piece)

    def _can_move(self, start, end, board) -> bool:
        return any(strategy.can_move(start, end, board) for strategy in self.movement_strategies)

    def _is_moving_diagonally(self, starting_cell, ending_cell) -> bool:
        return starting_cell.get_horizontal_distance(ending_cell) == 1 and starting_cell.get_vertical_distance(ending_cell) == 1

    def _is_moving_horizontally(self, starting_cell, ending_cell) -> bool:
        return starting_cell.get_horizontal_distance(ending_cell) == 1 and starting_cell.get_vertical_distance(ending_cell) == 0

    def _is_moving_vertically(self, starting_cell, ending_cell) -> bool:
        return starting_cell.get_horizontal_distance(ending_cell) == 0 and starting_cell.get_vertical_distance(ending_cell) == 1

    def _get_movement_direction(self, starting_cell, ending_cell) -> Direction:
        x = ending_cell.get_x() - starting_cell.get_x()
        y = ord(ending_cell.get_y()) - ord(starting_cell.get_y())
        if x == 0 and y == 0:
            return Direction.NONE
        if x == 0:
            return Direction.FORWARD_Y if y > 0 else Direction.BACKWARD_Y
        if y == 0:
            return Direction.FORWARD_X if x > 0 else Direction.BACKWARD_X
        if x == 1 and y == 1:
            return Direction.DIAGONAL_FORWARD_RIGHT
        if x == 1 and y == -1:
            return Direction.DIAGONAL_BACKWARD_RIGHT
        if x == -1 and y == 1:
            return Direction.DIAGONAL_FORWARD_LEFT
        if x == -1 and y == -1:
            return Direction.DIAGONAL_BACKWARD_LEFT
        return Direction.NONE
