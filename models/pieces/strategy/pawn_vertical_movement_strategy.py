from models.helpers.color import Color
from models.pieces.strategy.movement_strategy import MovementStrategy


class PawnVerticalMovementStrategy(MovementStrategy):

    def __init__(self, pawn):
        self._pawn = pawn

    def can_move(self, start, end, board) -> bool:
        if start.get_y() != end.get_y():
            # for a vertical movement the column character should be the same
            return False

        step = 1 if self._pawn.get_color() == Color.WHITE else -1  # determine the direction of the movement
        displacement = end.get_x() - start.get_x()

        if self._pawn.is_moving_for_first_time() and displacement == 2 * step:
            return not end.has_piece() and not board.get_board()[start.get_x() + step][ord(start.get_y()) - ord('a')].has_piece()

        return displacement == step and not end.has_piece()
