import itertools
from dataclasses import dataclass
from enum import Enum
from pathlib import Path

from pygame import Color, image


class TileKind(Enum):
    Ground = 0
    Wall = 1
    Water = 2


@dataclass
class Tile:
    color: Color
    kind: TileKind


@dataclass
class Map:
    width: int
    height: int
    tiles: list[list[Tile]]


def load_map(name: str) -> Map:
    p = Path("assets").joinpath("maps").joinpath(f"{name}.png")
    img = image.load(p)
    buf = image.tobytes(img, "RGBA")
    tiles = []

    for row in itertools.batched(buf, img.width * 4):
        tile_row = []
        for pixel in itertools.batched(row, 4):
            kind = None
            match pixel:
                case (151, 238, 155, 255):
                    kind = TileKind.Ground
                case (105, 209, 218, 255):
                    kind = TileKind.Water
                case (169, 169, 169, 255):
                    kind = TileKind.Wall

            assert kind is not None, f"Unknown color: `{pixel}`"

            t = Tile(color=Color(pixel), kind=kind)
            tile_row.append(t)
        tiles.append(tile_row)

    return Map(width=img.width, height=img.height, tiles=tiles)
