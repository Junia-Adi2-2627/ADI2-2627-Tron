from abc import ABC


class Tile(ABC):
    __sprite: str
    __crossable: bool

    def __init__(self, sprite: str, crossable: bool):
        self.__sprite = sprite
        self.__crossable = crossable

    @property
    def Sprite(self) -> str:
        return self.__sprite

    @property
    def Crossable(self) -> bool:
        return self.__crossable
