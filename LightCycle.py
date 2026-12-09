from Direction import Direction


class LightCycle:
    __x: int
    __y: int
    __sprite: str
    __alive: bool
    __direction: Direction

    def __init__(self, x: int, y: int):
        self.__x = x
        self.__y = y
        self.__direction = Direction()
        self.__sprite = "o"
        self.__alive = True

    def die(self):
        self.__alive = False
