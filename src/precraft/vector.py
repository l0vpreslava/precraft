from typing import NamedTuple


class Vec2i(NamedTuple):
    x: int
    y: int

    @property
    def w(self) -> int:
        return self.x

    @property
    def h(self) -> int:
        return self.y


class Vec2f(NamedTuple):
    x: float
    y: float
