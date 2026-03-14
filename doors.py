"""dxf_symbols/doors.py"""
import math
from ._base import DXFSymbol


class DoorSingle(DXFSymbol):
    """Standard single door — 0.9m × 2.1m, 90° swing. Origin = hinge point."""
    BLOCK_NAME = "SYM_DOOR_SINGLE"
    WIDTH, DEPTH, COLOR = 0.9, 0.9, 2

    def _draw(self, b):
        W = self.WIDTH
        self._line(b, 0, 0, W, 0)             # door leaf
        self._arc(b, 0, 0, W, 0, 90)          # swing arc
        self._circle(b, 0, 0, 0.04)           # hinge dot
        self._circle(b, W-0.08, 0, 0.03, c=6) # handle


class DoorDouble(DXFSymbol):
    """Double door — two 0.9m leaves, swing outward. Origin = center."""
    BLOCK_NAME = "SYM_DOOR_DOUBLE"
    WIDTH, DEPTH, COLOR = 1.8, 0.9, 2

    def _draw(self, b):
        W = 0.9
        self._line(b, 0, 0, W, 0);  self._arc(b, 0, 0, W, 0, 90)
        self._line(b, 0, 0, -W, 0); self._arc(b, 0, 0, W, 90, 180)
        self._circle(b, 0, 0, 0.04)


class DoorSliding(DXFSymbol):
    """Sliding door — 1.2m panel, track lines, direction arrow."""
    BLOCK_NAME = "SYM_DOOR_SLIDING"
    WIDTH, DEPTH, COLOR = 1.2, 0.08, 2

    def _draw(self, b):
        W, D = self.WIDTH, self.DEPTH
        self._rect(b, 0, -D/2, W, D/2)
        self._line(b, 0, D/2+0.05, W, D/2+0.05, c=8)
        self._line(b, 0, -D/2-0.05, W, -D/2-0.05, c=8)
        self._line(b, W*0.2, D/2+0.12, W*0.8, D/2+0.12)
        self._line(b, W*0.8, D/2+0.12, W*0.7, D/2+0.18)
        self._line(b, W*0.8, D/2+0.12, W*0.7, D/2+0.06)


class DoorBathroom(DXFSymbol):
    """Bathroom door — 0.75m, narrower than standard."""
    BLOCK_NAME = "SYM_DOOR_BATHROOM"
    WIDTH, DEPTH, COLOR = 0.75, 0.75, 2

    def _draw(self, b):
        W = self.WIDTH
        self._line(b, 0, 0, W, 0)
        self._arc(b, 0, 0, W, 0, 90)
        self._circle(b, 0, 0, 0.04)
        self._circle(b, W-0.07, 0, 0.025, c=6)
