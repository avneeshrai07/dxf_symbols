"""dxf_symbols/seating.py"""
import math
from ._base import DXFSymbol


class Chair(DXFSymbol):
    """Simple chair — square seat + backrest bar."""
    BLOCK_NAME = "SYM_CHAIR"
    WIDTH, DEPTH, COLOR = 0.45, 0.55, 5

    def _draw(self, b):
        S = 0.45
        self._rect(b, -S/2, -S/2, S/2, S/2)
        self._rect(b, -S/2, S/2, S/2, S/2+0.1)  # backrest
        self._line(b, -S/2+0.05, -S/2+0.05, S/2-0.05, -S/2+0.05, c=8)


class OfficeChair(DXFSymbol):
    """Swivel office chair — circle seat + backrest arc + wheel cross."""
    BLOCK_NAME = "SYM_OFFICECHAIR"
    WIDTH, DEPTH, COLOR = 0.65, 0.65, 5

    def _draw(self, b):
        R = 0.28
        self._circle(b, 0, 0, R)
        self._arc(b, 0, 0, R+0.09, 25, 155)
        self._line(b, 0, -0.12, 0, 0.12, c=8)
        self._line(b, -0.12, 0, 0.12, 0, c=8)


class Sofa2Seat(DXFSymbol):
    """2-seat sofa — body, 2 cushions, backrest, armrests."""
    BLOCK_NAME = "SYM_SOFA2"
    WIDTH, DEPTH, COLOR = 1.5, 0.85, 3

    def _draw(self, b):
        W, D = self.WIDTH, self.DEPTH
        self._rect(b, -W/2, -D/2, W/2, D/2)
        self._rect(b, -W/2, D/2-0.18, W/2, D/2)       # backrest
        self._rect(b, -W/2, -D/2, -W/2+0.1, D/2-0.18) # left arm
        self._rect(b, W/2-0.1, -D/2, W/2, D/2-0.18)   # right arm
        cw = (W-0.2)/2
        for i in range(2):
            x0 = -W/2+0.1+i*cw+0.03
            self._rect(b, x0, -D/2+0.05, x0+cw-0.06, D/2-0.22, c=8)


class Sofa3Seat(DXFSymbol):
    """3-seat sofa — 3 cushions."""
    BLOCK_NAME = "SYM_SOFA3"
    WIDTH, DEPTH, COLOR = 2.1, 0.9, 3

    def _draw(self, b):
        W, D = self.WIDTH, self.DEPTH
        self._rect(b, -W/2, -D/2, W/2, D/2)
        self._rect(b, -W/2, D/2-0.2, W/2, D/2)
        self._rect(b, -W/2, -D/2, -W/2+0.12, D/2-0.2)
        self._rect(b, W/2-0.12, -D/2, W/2, D/2-0.2)
        cw = (W-0.24)/3
        for i in range(3):
            x0 = -W/2+0.12+i*cw+0.03
            self._rect(b, x0, -D/2+0.05, x0+cw-0.06, D/2-0.24, c=8)


class DiningChair(DXFSymbol):
    """Dining chair — smaller seat, thin backrest, 4 leg circles."""
    BLOCK_NAME = "SYM_DININGCHAIR"
    WIDTH, DEPTH, COLOR = 0.42, 0.50, 5

    def _draw(self, b):
        S = 0.42
        self._rect(b, -S/2, -S/2, S/2, S/2)
        self._rect(b, -S/2+0.04, S/2, S/2-0.04, S/2+0.08)
        for lx, ly in [(-S/2+0.04, -S/2+0.04), (S/2-0.04, -S/2+0.04),
                        (-S/2+0.04, S/2-0.04),  (S/2-0.04, S/2-0.04)]:
            self._circle(b, lx, ly, 0.02, c=8)


class Stool(DXFSymbol):
    """Bar / counter stool — circle with cross."""
    BLOCK_NAME = "SYM_STOOL"
    WIDTH, DEPTH, COLOR = 0.4, 0.4, 5

    def _draw(self, b):
        self._circle(b, 0, 0, 0.2)
        self._line(b, -0.12, 0, 0.12, 0, c=8)
        self._line(b, 0, -0.12, 0, 0.12, c=8)
