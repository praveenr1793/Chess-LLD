from models.pieces.strategy.movement_strategy import MovementStrategy


class KingMovementStrategy(MovementStrategy):

    def can_move(self, start, end, board) -> bool:
        return True
