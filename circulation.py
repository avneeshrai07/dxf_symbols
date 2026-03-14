"""dxf_symbols/circulation.py"""
from ._base import DXFSymbol


class Staircase(DXFSymbol):
    """Staircase — tread lines + UP arrow + direction text."""
    BLOCK_NAME = "SYM_STAIR"
    WIDTH, DEPTH, COLOR = 1.2, 3.0, 7

    def _draw(self, b):
        W, D = self.WIDTH, self.DEPTH
        n = 12; td = D/n
        self._rect(b, -W/2, -D/2, W/2, D/2)
        for i in range(n+1):
            self._line(b, -W/2, -D/2+i*td, W/2, -D/2+i*td)
        self._line(b, 0, -D/2+0.2, 0, D/2-0.2, c=2)
        self._line(b, 0, D/2-0.2, -0.15, D/2-0.45, c=2)
        self._line(b, 0, D/2-0.2,  0.15, D/2-0.45, c=2)
        self._text(b, "UP", -0.12, 0, 0.18)


class Elevator(DXFSymbol):
    """Elevator shaft — square with X cross + door gap."""
    BLOCK_NAME = "SYM_ELEVATOR"
    WIDTH, DEPTH, COLOR = 1.4, 1.4, 7

    def _draw(self, b):
        S = self.WIDTH
        self._rect(b, -S/2, -S/2, S/2, S/2)
        self._line(b, -0.1, -S/2, -0.1, -S/2+0.25)
        self._line(b,  0.1, -S/2,  0.1, -S/2+0.25)
        self._line(b, -S/2, -S/2, S/2,  S/2, c=8)
        self._line(b,  S/2, -S/2,-S/2,  S/2, c=8)


class Ramp(DXFSymbol):
    """Accessibility ramp — rectangle with diagonal arrow."""
    BLOCK_NAME = "SYM_RAMP"
    WIDTH, DEPTH, COLOR = 1.2, 2.0, 7

    def _draw(self, b):
        W, D = self.WIDTH, self.DEPTH
        self._rect(b, -W/2, -D/2, W/2, D/2)
        self._line(b, -W/2, -D/2, W/2, D/2, c=8)
        self._line(b, W/2, D/2, W/2-0.2, D/2-0.3, c=2)
        self._line(b, W/2, D/2, W/2-0.3, D/2-0.1, c=2)
