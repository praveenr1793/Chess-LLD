from abc import ABC, abstractmethod
from collections import deque


class BoardGame(ABC):

    def __init__(self, board, players: deque):
        self.board = board
        self.players = players

    @abstractmethod
    def show_board(self) -> None:
        ...

    @abstractmethod
    def is_game_over(self) -> bool:
        ...

    def start_game(self) -> None:
        while True:
            current = self.players.popleft()  # get the current player
            # take a move decision from the player
            move = current.make_move()
            if move is None:
                raise Exception("Invalid Move")
            self.board.apply_move(move)  # TODO: implement try catch for keeping the game going in case of wrong move

            if self.is_game_over():
                print("Game Over")
                print(current.get_name() + " wins")
                break
            self.players.append(current)  # add the player back to the queue
