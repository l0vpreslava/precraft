from dataclasses import dataclass
from enum import Enum

from .entity import Entity


class CellKind(Enum):
    Ground = 0
    Wall = 1
    Water = 2


@dataclass
class Cell:
    occupied_by: Entity | None = None
    height: int = 0
    kind: CellKind = CellKind.Ground


class Grid:
    cells: list[list[Cell]]

    def __init__(self, width: int, height: int) -> None:
        self.cells = [[Cell() for _ in range(width)] for _ in range(height)]
