from models.pieces.strategy.movement_strategy import MovementStrategy


class PawnDiagonalMovementStrategy(MovementStrategy):

    def can_move(self, start, end, board) -> bool:
        return True  # todo
