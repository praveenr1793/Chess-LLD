from models.pieces.strategy.movement_strategy import MovementStrategy


class HorizontalMovementStrategy(MovementStrategy):

    def can_move(self, start, end, board) -> bool:
        if start.get_x() != end.get_x():
            # for a horizontal movement the row number should be the same
            return False

        step = 1 if ord(end.get_y()) > ord(start.get_y()) else -1  # determine the direction of the movement
        current_column = ord(start.get_y()) + step

        while current_column != ord(end.get_y()) and 0 <= current_column < 8:
            if board.get_board()[start.get_x()][current_column - ord('a')].has_piece():
                return False  # there is a piece in the way
            current_column += step

        return not end.has_piece() or end.get_piece().get_color() != start.get_piece().get_color()
