from .vector import Vec2i


class Entity:
    position: Vec2i
    size: Vec2i

    def __init__(self, position: Vec2i, size: Vec2i) -> None:
        self.position = position
        self.size = size
