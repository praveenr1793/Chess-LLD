from models.pieces.strategy.movement_strategy import MovementStrategy


class VerticalMovementStrategy(MovementStrategy):

    def can_move(self, start, end, board) -> bool:
        if start.get_y() != end.get_y():
            # for a vertical movement the column character should be the same
            return False

        step = 1 if end.get_x() > start.get_x() else -1  # determine the direction of the movement
        current_row = start.get_x() + step

        while current_row != end.get_x() and 0 <= current_row < 8:
            if board.get_board()[current_row][ord(start.get_y()) - ord('a')].has_piece():
                return False  # there is a piece in the way
            current_row += step

        return not end.has_piece() or end.get_piece().get_color() != start.get_piece().get_color()
