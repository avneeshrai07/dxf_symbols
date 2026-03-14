"""dxf_symbols/kitchen.py"""
from ._base import DXFSymbol


class Refrigerator(DXFSymbol):
    """Fridge — rectangle, freezer divider, handle, hinges."""
    BLOCK_NAME = "SYM_FRIDGE"
    WIDTH, DEPTH, COLOR = 0.7, 0.7, 6

    def _draw(self, b):
        W, D = self.WIDTH, self.DEPTH
        self._rect(b, -W/2, -D/2, W/2, D/2)
        self._line(b, -W/2, 0, W/2, 0, c=8)               # freezer line
        self._line(b, W/2-0.08, -D/4, W/2-0.08, D/4)      # handle
        self._circle(b, -W/2+0.04,  D/2-0.04, 0.03, c=8)  # hinge top
        self._circle(b, -W/2+0.04, -D/2+0.04, 0.03, c=8)  # hinge bottom


class Stove(DXFSymbol):
    """Hob/stove top — 4 burner circles."""
    BLOCK_NAME = "SYM_STOVE"
    WIDTH, DEPTH, COLOR = 0.6, 0.6, 1

    def _draw(self, b):
        W, D = self.WIDTH, self.DEPTH
        self._rect(b, -W/2, -D/2, W/2, D/2)
        for bx, by in [(-W/4,-D/4),(-W/4,D/4),(W/4,-D/4),(W/4,D/4)]:
            self._circle(b, bx, by, 0.09)
            self._circle(b, bx, by, 0.04, c=8)


class KitchenCounter(DXFSymbol):
    """Straight worktop/counter — 2.4m standard run."""
    BLOCK_NAME = "SYM_COUNTER"
    WIDTH, DEPTH, COLOR = 2.4, 0.6, 3

    def _draw(self, b):
        W, D = self.WIDTH, self.DEPTH
        self._rect(b, -W/2, -D/2, W/2, D/2)
        self._line(b, -W/2, D/2-0.05, W/2, D/2-0.05, c=8)  # back edge


class Dishwasher(DXFSymbol):
    """Dishwasher — square unit."""
    BLOCK_NAME = "SYM_DISHWASHER"
    WIDTH, DEPTH, COLOR = 0.6, 0.6, 6

    def _draw(self, b):
        self._rect(b, -0.3, -0.3, 0.3, 0.3)
        self._circle(b, 0, 0, 0.12, c=8)
        self._circle(b, 0, 0, 0.04, c=6)


class Microwave(DXFSymbol):
    BLOCK_NAME = "SYM_MICROWAVE"
    WIDTH, DEPTH, COLOR = 0.5, 0.35, 6

    def _draw(self, b):
        W, D = self.WIDTH, self.DEPTH
        self._rect(b, -W/2, -D/2, W/2, D/2)
        self._rect(b, -W/2+0.04, -D/2+0.04, W/2-0.12, D/2-0.04, c=8)  # door
        self._line(b, W/2-0.10, -D/2, W/2-0.10, D/2, c=8)              # control panel
