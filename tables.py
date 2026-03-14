"""dxf_symbols/tables.py"""
from ._base import DXFSymbol


class Desk(DXFSymbol):
    """Office desk — body + monitor + front modesty panel."""
    BLOCK_NAME = "SYM_DESK"
    WIDTH, DEPTH, COLOR = 1.4, 0.7, 3

    def _draw(self, b):
        W, D = self.WIDTH, self.DEPTH
        self._rect(b, -W/2, -D/2, W/2, D/2)
        self._rect(b, -W/2, -D/2, W/2, -D/2+0.08)         # front panel
        self._rect(b, -0.2, -D/2+0.1, 0.2, -D/2+0.28, c=6) # monitor


class CoffeeTable(DXFSymbol):
    """Coffee table — rectangle with 4 visible leg circles."""
    BLOCK_NAME = "SYM_COFFEETABLE"
    WIDTH, DEPTH, COLOR = 1.1, 0.6, 3

    def _draw(self, b):
        W, D = self.WIDTH, self.DEPTH
        self._rect(b, -W/2, -D/2, W/2, D/2)
        for lx, ly in [(-W/2+0.08,-D/2+0.08),(W/2-0.08,-D/2+0.08),
                        (-W/2+0.08, D/2-0.08),(W/2-0.08, D/2-0.08)]:
            self._circle(b, lx, ly, 0.04, c=8)


class DiningTable4(DXFSymbol):
    """4-seat dining table — table + 4 chair outlines."""
    BLOCK_NAME = "SYM_DININGTABLE4"
    WIDTH, DEPTH, COLOR = 1.2, 0.8, 3

    def _draw(self, b):
        W, D = self.WIDTH, self.DEPTH
        self._rect(b, -W/2, -D/2, W/2, D/2)
        for x, y, w, d in [(-W/2-0.45, 0, 0.42, 0.42),(W/2+0.03, 0, 0.42, 0.42),
                             (0,-D/2-0.45, 0.42, 0.42),(0, D/2+0.03, 0.42, 0.42)]:
            self._rect(b, x-w/2, y-d/2, x+w/2, y+d/2, c=8)


class DiningTable6(DXFSymbol):
    """6-seat dining table."""
    BLOCK_NAME = "SYM_DININGTABLE6"
    WIDTH, DEPTH, COLOR = 1.8, 0.9, 3

    def _draw(self, b):
        W, D = self.WIDTH, self.DEPTH
        self._rect(b, -W/2, -D/2, W/2, D/2)
        S = 0.42
        for x in [-W/4, W/4]:
            self._rect(b, x-S/2,-D/2-0.45, x+S/2,-D/2-0.03, c=8)
            self._rect(b, x-S/2, D/2+0.03, x+S/2, D/2+0.45, c=8)
        for y in [0]:
            self._rect(b,-W/2-0.45, y-S/2,-W/2-0.03, y+S/2, c=8)
            self._rect(b, W/2+0.03, y-S/2, W/2+0.45, y+S/2, c=8)


class MeetingTable(DXFSymbol):
    """Conference table — 2.4m, center line."""
    BLOCK_NAME = "SYM_MEETINGTABLE"
    WIDTH, DEPTH, COLOR = 2.4, 1.2, 3

    def _draw(self, b):
        W, D = self.WIDTH, self.DEPTH
        self._rect(b, -W/2, -D/2, W/2, D/2)
        self._line(b, -W/2, 0, W/2, 0, c=8)


class SideTable(DXFSymbol):
    """Bedside / side table — small square."""
    BLOCK_NAME = "SYM_SIDETABLE"
    WIDTH, DEPTH, COLOR = 0.5, 0.5, 3

    def _draw(self, b):
        W = 0.5
        self._rect(b, -W/2, -W/2, W/2, W/2)
        self._circle(b, 0, 0, 0.06, c=8)  # lamp circle
