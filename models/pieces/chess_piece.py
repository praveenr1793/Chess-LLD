from abc import ABC, abstractmethod


class ChessPiece(ABC):

    @abstractmethod
    def make_move(self, starting_cell, ending_cell, board) -> None:
        ...

    @abstractmethod
    def set_killed(self, killed: bool) -> None:
        ...

    @abstractmethod
    def is_killed(self) -> bool:
        ...

    @abstractmethod
    def can_move(self, starting_cell, ending_cell, board) -> bool:
        ...

    @abstractmethod
    def list_possible_moves(self, current_cell) -> None:
        ...

    @abstractmethod
    def is_moving_for_first_time(self) -> bool:
        ...

    @abstractmethod
    def get_color(self):
        ...

    @abstractmethod
    def get_piece_symbol(self) -> str:
        ...
