class Pair:

    def __init__(self, x: int, y: str):
        self._x = x
        self._y = y

    def get_x(self) -> int:
        return self._x

    def get_y(self) -> str:
        return self._y
