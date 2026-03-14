"""dxf_symbols/equipment.py"""
from ._base import DXFSymbol
import math


class Printer(DXFSymbol):
    BLOCK_NAME = "SYM_PRINTER"
    WIDTH, DEPTH, COLOR = 0.5, 0.45, 6

    def _draw(self, b):
        W, D = self.WIDTH, self.DEPTH
        self._rect(b, -W/2, -D/2, W/2, D/2)
        self._rect(b, -W/2+0.08, D/2, W/2-0.08, D/2+0.1, c=8)  # paper tray
        self._line(b, -W/2, -D/2+0.08, W/2, -D/2+0.08, c=8)


class Whiteboard(DXFSymbol):
    """Wall-mounted whiteboard — thin wide panel + tray."""
    BLOCK_NAME = "SYM_WHITEBOARD"
    WIDTH, DEPTH, COLOR = 1.8, 0.08, 7

    def _draw(self, b):
        W = self.WIDTH
        self._rect(b, -W/2, -0.04, W/2, 0.04)
        self._rect(b, -W/2, -0.08, W/2, -0.04, c=8)


class Plant(DXFSymbol):
    """Potted plant — central circle + 6 leaf circles."""
    BLOCK_NAME = "SYM_PLANT"
    WIDTH, DEPTH, COLOR = 0.5, 0.5, 3

    def _draw(self, b):
        self._circle(b, 0, 0, 0.2)
        for ang in range(0, 360, 60):
            r = math.radians(ang)
            self._circle(b, 0.15*math.cos(r), 0.15*math.sin(r), 0.09)
        self._circle(b, 0, 0, 0.05, c=2)


class TV(DXFSymbol):
    """Wall TV — thin wide panel + stand."""
    BLOCK_NAME = "SYM_TV"
    WIDTH, DEPTH, COLOR = 1.4, 0.1, 7

    def _draw(self, b):
        W = self.WIDTH
        self._rect(b, -W/2, 0, W/2, 0.1)
        self._line(b, -0.12, -0.12, 0.12, -0.12)
        self._line(b, -0.04, -0.12, -0.04, 0)
        self._line(b,  0.04, -0.12,  0.04, 0)


class ReceptionDesk(DXFSymbol):
    """Reception/front desk — L-shape + curved front."""
    BLOCK_NAME = "SYM_RECEPTION"
    WIDTH, DEPTH, COLOR = 1.8, 0.85, 3

    def _draw(self, b):
        W, D = self.WIDTH, self.DEPTH
        self._rect(b, -W/2, -D/2, W/2, D/2)
        self._line(b, -W/2, -D/2+0.15, W/2, -D/2+0.15, c=8)
        self._arc(b, -W/2, -D/2, 0.4, 0, 90)


class WaterCooler(DXFSymbol):
    BLOCK_NAME = "SYM_WATERCOOLER"
    WIDTH, DEPTH, COLOR = 0.35, 0.35, 6

    def _draw(self, b):
        self._circle(b, 0, 0, 0.175)
        self._circle(b, 0, 0.05, 0.07, c=4)  # bottle
        self._circle(b, 0, 0, 0.04, c=8)


class ACUnit(DXFSymbol):
    """Wall-mounted AC indoor unit — thin wide rectangle."""
    BLOCK_NAME = "SYM_AC"
    WIDTH, DEPTH, COLOR = 0.9, 0.2, 6

    def _draw(self, b):
        W, D = self.WIDTH, self.DEPTH
        self._rect(b, -W/2, -D/2, W/2, D/2)
        for x in [-W/3, 0, W/3]:
            self._line(b, x, -D/2+0.03, x, D/2-0.03, c=8)
