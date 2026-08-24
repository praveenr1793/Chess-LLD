from abc import ABC, abstractmethod


class MovementStrategy(ABC):

    @abstractmethod
    def can_move(self, start, end, board) -> bool:
        ...
