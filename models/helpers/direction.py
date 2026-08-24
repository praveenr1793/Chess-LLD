from enum import Enum, auto


class Direction(Enum):
    FORWARD_Y = auto()
    BACKWARD_Y = auto()
    FORWARD_X = auto()
    BACKWARD_X = auto()
    DIAGONAL_FORWARD_RIGHT = auto()
    DIAGONAL_FORWARD_LEFT = auto()
    DIAGONAL_BACKWARD_RIGHT = auto()
    DIAGONAL_BACKWARD_LEFT = auto()
    NONE = auto()
