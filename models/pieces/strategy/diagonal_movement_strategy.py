from models.pieces.strategy.movement_strategy import MovementStrategy


class DiagonalMovementStrategy(MovementStrategy):

    def can_move(self, start, end, board) -> bool:
        return True
