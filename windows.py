"""dxf_symbols/windows.py"""
from ._base import DXFSymbol


class WindowStandard(DXFSymbol):
    """Standard casement window — 1.2m wide, 4-pane, sill at 900mm."""
    BLOCK_NAME = "SYM_WINDOW_STANDARD"
    WIDTH, DEPTH, COLOR = 1.2, 0.24, 4

    def _draw(self, b):
        W = self.WIDTH
        for y in [-0.12, -0.05, 0.05, 0.12]: self._line(b, 0, y, W, y)
        self._line(b, W/2, -0.12, W/2, 0.12)  # center mullion


class WindowLarge(DXFSymbol):
    """Large floor-to-ceiling window — 2.0m, 3 panels."""
    BLOCK_NAME = "SYM_WINDOW_LARGE"
    WIDTH, DEPTH, COLOR = 2.0, 0.24, 4

    def _draw(self, b):
        W = self.WIDTH
        for y in [-0.12, -0.05, 0.05, 0.12]: self._line(b, 0, y, W, y)
        for x in [W/3, 2*W/3]: self._line(b, x, -0.12, x, 0.12)


class WindowBathroom(DXFSymbol):
    """Small frosted bathroom window — 0.6m, high sill 1500mm."""
    BLOCK_NAME = "SYM_WINDOW_BATHROOM"
    WIDTH, DEPTH, COLOR = 0.6, 0.24, 4

    def _draw(self, b):
        W = self.WIDTH
        for y in [-0.12, -0.05, 0.05, 0.12]: self._line(b, 0, y, W, y)
        for i in range(1, 4): self._line(b, W*i/4, -0.04, W*i/4, 0.04, c=8)


class WindowVentilation(DXFSymbol):
    """Tiny ventilation window — 0.4m, louvre slats, sill 2000mm."""
    BLOCK_NAME = "SYM_WINDOW_VENTILATION"
    WIDTH, DEPTH, COLOR = 0.4, 0.2, 4

    def _draw(self, b):
        W = self.WIDTH
        for y in [-0.10, -0.04, 0.04, 0.10]: self._line(b, 0, y, W, y)
        for i in range(1, 3): self._line(b, 0, -0.04+i*0.04, W, -0.04+i*0.04, c=8)
