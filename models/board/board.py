from abc import ABC, abstractmethod


class Board(ABC):

    @abstractmethod
    def display(self) -> None:
        ...

    @abstractmethod
    def apply_move(self, move) -> None:
        ...

    @abstractmethod
    def set_piece(self, piece, row: int, col: str) -> None:
        ...
