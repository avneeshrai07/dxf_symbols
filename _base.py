"""
dxf_symbols/_base.py
Base class for every DXF symbol object.
"""
import math
import ezdxf
from ezdxf.document import Drawing


class DXFSymbol:
    """
    Base class. Subclass it and override `_draw(blk)`.

    Usage:
        desk = Desk()
        desk.place(msp, x=3.0, y=4.5, rotation=90)

    Or register into a shared doc first (avoids duplicate block definitions):
        desk.register(doc)
        desk.place(msp, x=3.0, y=4.5)
    """

    # ── Subclasses must set these ──────────────────────────
    BLOCK_NAME: str = "SYM_BASE"   # unique DXF block name
    WIDTH:  float = 1.0            # meters
    DEPTH:  float = 1.0            # meters
    COLOR:  int   = 7              # default DXF color index

    def __init__(self):
        self._registered_docs: set = set()

    # ── Primitive helpers ──────────────────────────────────
    @staticmethod
    def _a(color=7):
        return {"color": color}

    def _rect(self, b, x0, y0, x1, y1, c=None):
        c = c or self.COLOR
        b.add_lwpolyline([(x0,y0),(x1,y0),(x1,y1),(x0,y1)],
                         close=True, dxfattribs=self._a(c))

    def _line(self, b, x0, y0, x1, y1, c=None):
        c = c or self.COLOR
        b.add_line((x0,y0),(x1,y1), dxfattribs=self._a(c))

    def _circle(self, b, cx, cy, r, c=None):
        c = c or self.COLOR
        b.add_circle((cx,cy), r, dxfattribs=self._a(c))

    def _arc(self, b, cx, cy, r, start, end, c=None):
        c = c or self.COLOR
        b.add_arc((cx,cy), r, start_angle=start, end_angle=end,
                  dxfattribs=self._a(c))

    def _text(self, b, text, x, y, height=0.15, c=3):
        b.add_text(text, dxfattribs={"height": height, "color": c,
                                     "insert": (x, y)})

    # ── Core API ───────────────────────────────────────────
    def _draw(self, blk):
        """Override in subclass: draw geometry into `blk`."""
        raise NotImplementedError

    def register(self, doc: Drawing):
        """Register block into a DXF document (idempotent)."""
        doc_id = id(doc)
        if doc_id not in self._registered_docs:
            if self.BLOCK_NAME not in doc.blocks:
                blk = doc.blocks.new(name=self.BLOCK_NAME)
                self._draw(blk)
            self._registered_docs.add(doc_id)

    def place(self, msp, x: float, y: float,
              rotation: float = 0.0, scale: float = 1.0):
        """
        Insert this symbol into modelspace.
        Auto-registers into the parent doc if not already done.
        """
        doc = msp.doc
        self.register(doc)
        msp.add_blockref(
            self.BLOCK_NAME,
            insert=(x, y),
            dxfattribs={"rotation": rotation,
                        "xscale": scale, "yscale": scale}
        )

    def __repr__(self):
        return (f"<{self.__class__.__name__} "
                f"block={self.BLOCK_NAME} "
                f"{self.WIDTH}m×{self.DEPTH}m>")
