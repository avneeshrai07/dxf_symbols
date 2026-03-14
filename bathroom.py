"""dxf_symbols/bathroom.py"""
from ._base import DXFSymbol


class Toilet(DXFSymbol):
    """WC toilet — tank rectangle + bowl arcs + seat arc."""
    BLOCK_NAME = "SYM_TOILET"
    WIDTH, DEPTH, COLOR = 0.38, 0.7, 4

    def _draw(self, b):
        self._rect(b, -0.19, 0.10, 0.19, 0.42)           # cistern/tank
        self._arc(b, 0, -0.12, 0.22, 200, 340)            # outer bowl arc
        self._arc(b, 0, -0.12, 0.19, 205, 335, c=7)       # seat inner arc
        self._line(b, -0.19, 0.10, -0.22, -0.04)          # left side line
        self._line(b,  0.19, 0.10,  0.22, -0.04)          # right side line
        self._circle(b, 0, 0.28, 0.03, c=8)               # flush button


class SinkBathroom(DXFSymbol):
    """Pedestal / wall-hung bathroom sink — oval basin, two taps."""
    BLOCK_NAME = "SYM_SINK_BATHROOM"
    WIDTH, DEPTH, COLOR = 0.5, 0.4, 4

    def _draw(self, b):
        self._rect(b, -0.25, -0.2, 0.25, 0.2)
        self._circle(b, 0, 0, 0.14)
        self._circle(b, 0, 0, 0.03, c=8)        # drain
        self._circle(b, -0.10,  0.14, 0.025, c=6)  # hot tap
        self._circle(b,  0.10,  0.14, 0.025, c=6)  # cold tap


class SinkKitchen(DXFSymbol):
    """Double-bowl kitchen sink."""
    BLOCK_NAME = "SYM_SINK_KITCHEN"
    WIDTH, DEPTH, COLOR = 0.8, 0.5, 4

    def _draw(self, b):
        W, D = self.WIDTH, self.DEPTH
        self._rect(b, -W/2, -D/2, W/2, D/2)
        self._rect(b, -W/2+0.04, -D/2+0.04, -0.02, D/2-0.04)   # left bowl
        self._rect(b,  0.02, -D/2+0.04,  W/2-0.04, D/2-0.04)   # right bowl
        self._circle(b, -W/4+0.02, 0, 0.03, c=8)
        self._circle(b,  W/4-0.02, 0, 0.03, c=8)
        self._circle(b, 0, D/2-0.10, 0.025, c=6)  # mixer tap


class Bathtub(DXFSymbol):
    """Bathtub — outer shell, inner recess, drain, taps."""
    BLOCK_NAME = "SYM_BATHTUB"
    WIDTH, DEPTH, COLOR = 0.75, 1.7, 4

    def _draw(self, b):
        W, D = self.WIDTH, self.DEPTH
        self._rect(b, -W/2, -D/2, W/2, D/2)
        self._rect(b, -W/2+0.08, -D/2+0.12, W/2-0.08, D/2-0.12)  # inner
        self._circle(b, 0, D/2-0.18, 0.04, c=8)        # drain
        self._circle(b, -0.10, -D/2+0.14, 0.025, c=6)  # tap
        self._circle(b,  0.10, -D/2+0.14, 0.025, c=6)


class Shower(DXFSymbol):
    """Shower cubicle — square with cross hatch + drain + head."""
    BLOCK_NAME = "SYM_SHOWER"
    WIDTH, DEPTH, COLOR = 0.9, 0.9, 4

    def _draw(self, b):
        S = self.WIDTH
        self._rect(b, 0, 0, S, S)
        step = 0.15; n = int(S/step)
        for i in range(1, n):
            self._line(b, i*step, 0, 0, i*step, c=8)
            self._line(b, S-i*step, S, S, S-i*step, c=8)
        self._circle(b, S/2, S/2, 0.04, c=8)        # floor drain
        self._circle(b, S*0.8, S*0.8, 0.06, c=6)    # shower head


class Urinal(DXFSymbol):
    """Urinal — wall-mounted, top-down."""
    BLOCK_NAME = "SYM_URINAL"
    WIDTH, DEPTH, COLOR = 0.35, 0.30, 4

    def _draw(self, b):
        self._rect(b, -0.175, 0, 0.175, 0.12)          # wall mount
        self._arc(b, 0, 0, 0.175, 180, 360)             # bowl front arc
        self._circle(b, 0, 0, 0.03, c=8)                # drain
