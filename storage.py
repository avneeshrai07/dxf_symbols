"""dxf_symbols/storage.py"""
from ._base import DXFSymbol


class Wardrobe(DXFSymbol):
    """Built-in wardrobe — 2 doors with hanging rail arcs."""
    BLOCK_NAME = "SYM_WARDROBE"
    WIDTH, DEPTH, COLOR = 1.8, 0.6, 6

    def _draw(self, b):
        W, D = self.WIDTH, self.DEPTH
        self._rect(b, -W/2, -D/2, W/2, D/2)
        self._line(b, 0, -D/2, 0, D/2)                  # door split
        self._arc(b, -W/4, -D/2, W/4, 0, 180, c=8)      # left rail
        self._arc(b,  W/4, -D/2, W/4, 0, 180, c=8)      # right rail


class Bookshelf(DXFSymbol):
    """Bookshelf — rectangle with 4 shelf dividers."""
    BLOCK_NAME = "SYM_BOOKSHELF"
    WIDTH, DEPTH, COLOR = 1.0, 0.3, 6

    def _draw(self, b):
        W, D = self.WIDTH, self.DEPTH
        self._rect(b, -W/2, -D/2, W/2, D/2)
        for x in [-W/4, 0, W/4]:
            self._line(b, x, -D/2, x, D/2, c=8)


class FilingCabinet(DXFSymbol):
    """3-drawer filing cabinet."""
    BLOCK_NAME = "SYM_FILING"
    WIDTH, DEPTH, COLOR = 0.45, 0.62, 6

    def _draw(self, b):
        W, D = self.WIDTH, self.DEPTH
        self._rect(b, -W/2, -D/2, W/2, D/2)
        for i in range(1, 3):
            self._line(b, -W/2, -D/2+i*D/3, W/2, -D/2+i*D/3, c=8)
        for i in range(3):
            self._line(b, -0.06, -D/2+i*D/3+0.06, 0.06, -D/2+i*D/3+0.06, c=6)


class StorageUnit(DXFSymbol):
    """Generic storage/cabinet unit."""
    BLOCK_NAME = "SYM_STORAGE"
    WIDTH, DEPTH, COLOR = 1.2, 0.4, 6

    def _draw(self, b):
        W, D = self.WIDTH, self.DEPTH
        self._rect(b, -W/2, -D/2, W/2, D/2)
        self._line(b, 0, -D/2, 0, D/2, c=8)
        self._line(b, -W/2, 0, W/2, 0, c=8)
