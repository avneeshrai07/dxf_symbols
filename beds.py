"""dxf_symbols/beds.py"""
from ._base import DXFSymbol


class BedSingle(DXFSymbol):
    """Single bed — 1.0m×2.0m, headboard, 1 pillow."""
    BLOCK_NAME = "SYM_BED_SINGLE"
    WIDTH, DEPTH, COLOR = 1.0, 2.0, 1

    def _draw(self, b):
        W, D = self.WIDTH, self.DEPTH
        self._rect(b, -W/2, -D/2, W/2, D/2)                       # mattress
        self._rect(b, -W/2, D/2-0.08, W/2, D/2+0.15)              # headboard
        self._rect(b, -W/2+0.12, D/2-0.45, W/2-0.12, D/2-0.08, c=8) # pillow
        self._line(b, -W/2, -D/2+0.5, W/2, -D/2+0.5, c=8)        # sheet fold


class BedDouble(DXFSymbol):
    """Double bed — 1.6m×2.0m, headboard, 2 pillows."""
    BLOCK_NAME = "SYM_BED_DOUBLE"
    WIDTH, DEPTH, COLOR = 1.6, 2.0, 1

    def _draw(self, b):
        W, D = self.WIDTH, self.DEPTH
        self._rect(b, -W/2, -D/2, W/2, D/2)
        self._rect(b, -W/2, D/2-0.08, W/2, D/2+0.15)
        self._rect(b, -W/2+0.08, D/2-0.45, -0.05, D/2-0.08, c=8)  # left pillow
        self._rect(b, 0.05, D/2-0.45, W/2-0.08, D/2-0.08, c=8)    # right pillow
        self._line(b, -W/2, -D/2+0.5, W/2, -D/2+0.5, c=8)
        self._line(b, 0, D/2-0.45, 0, D/2-0.08, c=8)               # center seam


class BedKing(DXFSymbol):
    """King bed — 1.8m×2.1m, headboard, 2 pillows."""
    BLOCK_NAME = "SYM_BED_KING"
    WIDTH, DEPTH, COLOR = 1.8, 2.1, 1

    def _draw(self, b):
        W, D = self.WIDTH, self.DEPTH
        self._rect(b, -W/2, -D/2, W/2, D/2)
        self._rect(b, -W/2, D/2-0.08, W/2, D/2+0.18)
        self._rect(b, -W/2+0.08, D/2-0.48, -0.05, D/2-0.08, c=8)
        self._rect(b, 0.05, D/2-0.48, W/2-0.08, D/2-0.08, c=8)
        self._line(b, -W/2, -D/2+0.55, W/2, -D/2+0.55, c=8)
        self._line(b, 0, D/2-0.48, 0, D/2-0.08, c=8)


class BunkBed(DXFSymbol):
    """Bunk bed — top-down shows double footprint with dashed upper."""
    BLOCK_NAME = "SYM_BED_BUNK"
    WIDTH, DEPTH, COLOR = 1.0, 2.0, 1

    def _draw(self, b):
        W, D = self.WIDTH, self.DEPTH
        self._rect(b, -W/2, -D/2, W/2, D/2)          # lower bed solid
        # Upper bunk outline (dashed — drawn as dotted lines manually)
        off = 0.06
        for xs, ys, xe, ye in [
            (-W/2+off,-D/2+off, W/2-off,-D/2+off),
            ( W/2-off,-D/2+off, W/2-off, D/2-off),
            ( W/2-off, D/2-off,-W/2+off, D/2-off),
            (-W/2+off, D/2-off,-W/2+off,-D/2+off),
        ]:
            self._line(b, xs, ys, xe, ye, c=8)
        self._text(b, "BUNK", -0.2, 0, h=0.15)
