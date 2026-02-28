import pygame

from .entity import Entity
from .grid import CellKind, Grid
from .map import Map, TileKind, load_map
from .vector import Vec2i

CELL_SIZE = 15


class Game:
    screen: pygame.Surface
    clock: pygame.Clock
    running: bool
    grid: Grid
    entities: list[Entity]
    map: Map

    def __init__(self) -> None:
        self.screen = pygame.display.set_mode((64 * 15, 64 * 15))
        self.clock = pygame.time.Clock()
        self.running = False

        self.map = load_map("map")
        print(self.map)

        self.grid = Grid(self.map.width, self.map.height)
        for y, row in enumerate(self.map.tiles):
            for x, tile in enumerate(row):
                match tile.kind:
                    case TileKind.Ground:
                        self.grid.cells[y][x].kind = CellKind.Ground
                    case TileKind.Wall:
                        self.grid.cells[y][x].kind = CellKind.Wall
                    case TileKind.Water:
                        self.grid.cells[y][x].kind = CellKind.Water

        self.entities = []

    def deinit(self) -> None:
        pygame.quit()

    def close(self) -> None:
        self.running = False

    def run(self) -> None:
        self.running = True

        while self.running:
            self.update()
            self.draw()

            pygame.display.flip()
            self.clock.tick(60)

    def update(self) -> None:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    self.add_entity()

    def draw(self) -> None:
        self.draw_map()
        for entity in self.entities:
            x = entity.position.x * CELL_SIZE
            y = entity.position.y * CELL_SIZE
            width = entity.size.w * CELL_SIZE
            height = entity.size.h * CELL_SIZE

            pygame.draw.rect(self.screen, "yellow", pygame.Rect(x, y, width, height))

        for i, row in enumerate(self.grid.cells):
            for j, cell in enumerate(row):
                color = "green"
                width = cell.height + 1

                if cell.occupied_by is not None:
                    color = "red"
                elif cell.kind == CellKind.Wall:
                    color = "black"
                elif cell.kind == CellKind.Water:
                    color = "blue"

                pygame.draw.rect(
                    self.screen,
                    color,
                    pygame.Rect(j * CELL_SIZE, i * CELL_SIZE, CELL_SIZE, CELL_SIZE),
                    width=width,
                )

    def add_entity(self) -> None:
        entity = Entity(Vec2i(1, 1), Vec2i(3, 4))
        self.entities.append(entity)
        for x in range(entity.position.x, entity.position.x + entity.size.w):
            for y in range(entity.position.y, entity.position.y + entity.size.h):
                self.grid.cells[y][x].occupied_by = entity

    def draw_map(self) -> None:
        for y, row in enumerate(self.map.tiles):
            for x, tile in enumerate(row):
                pygame.draw.rect(
                    self.screen,
                    tile.color,
                    pygame.Rect(x * CELL_SIZE, y * CELL_SIZE, CELL_SIZE, CELL_SIZE),
                )
