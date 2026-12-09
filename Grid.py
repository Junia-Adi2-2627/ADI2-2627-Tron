from Empty import Empty
from Tile import Tile
from Wall import Wall


class Grid:
    __height: int
    __width: int
    __tiles: list[list[Tile]]

    def __init__(self, height: int, width: int):
        self.__height = height
        self.__width = width
        self.__tiles = []
        for row in range(self.__height):
            line = []
            for column in range(self.__width):
                line.append(Empty())
            self.__tiles.append(line)

    @property
    def Height(self) -> int:
        return self.__height

    @property
    def Width(self) -> int:
        return self.__width

    def placeWallAt(self, x: int, y: int) -> None:
        self.__tiles[y][x] = Wall()

    def isTileCrossableAt(self, x: int, y: int) -> bool:
        return self.__tiles[y][x].Crossable

    def getSpriteAt(self, x: int, y: int) -> str:
        return self.__tiles[y][x].Sprite
