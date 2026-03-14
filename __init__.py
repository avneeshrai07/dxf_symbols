"""
dxf_symbols — Reusable DXF architectural symbol library
========================================================

Usage
-----
from dxf_symbols import BedDouble, Toilet, DoorSingle, Desk
import ezdxf

doc = ezdxf.new("R2010")
doc.header["$INSUNITS"] = 6   # meters
msp = doc.modelspace()

bed   = BedDouble()
bed.place(msp, x=3.5, y=2.0, rotation=90)

toilet = Toilet()
toilet.place(msp, x=1.0, y=6.5, rotation=180)

doc.saveas("my_plan.dxf")

All symbols auto-register their block on first `.place()` call.
"""

# Doors
from .doors import DoorSingle, DoorDouble, DoorSliding, DoorBathroom

# Windows
from .windows import WindowStandard, WindowLarge, WindowBathroom, WindowVentilation

# Seating
from .seating import Chair, OfficeChair, Sofa2Seat, Sofa3Seat, DiningChair, Stool

# Tables & Desks
from .tables import Desk, CoffeeTable, DiningTable4, DiningTable6, MeetingTable, SideTable

# Beds
from .beds import BedSingle, BedDouble, BedKing, BunkBed

# Bathroom
from .bathroom import Toilet, SinkBathroom, SinkKitchen, Bathtub, Shower, Urinal

# Storage
from .storage import Wardrobe, Bookshelf, FilingCabinet, StorageUnit

# Kitchen
from .kitchen import Refrigerator, Stove, KitchenCounter, Dishwasher, Microwave

# Circulation
from .circulation import Staircase, Elevator, Ramp

# Equipment
from .equipment import Printer, Whiteboard, Plant, TV, ReceptionDesk, WaterCooler, ACUnit

__all__ = [
    # Doors
    "DoorSingle","DoorDouble","DoorSliding","DoorBathroom",
    # Windows
    "WindowStandard","WindowLarge","WindowBathroom","WindowVentilation",
    # Seating
    "Chair","OfficeChair","Sofa2Seat","Sofa3Seat","DiningChair","Stool",
    # Tables
    "Desk","CoffeeTable","DiningTable4","DiningTable6","MeetingTable","SideTable",
    # Beds
    "BedSingle","BedDouble","BedKing","BunkBed",
    # Bathroom
    "Toilet","SinkBathroom","SinkKitchen","Bathtub","Shower","Urinal",
    # Storage
    "Wardrobe","Bookshelf","FilingCabinet","StorageUnit",
    # Kitchen
    "Refrigerator","Stove","KitchenCounter","Dishwasher","Microwave",
    # Circulation
    "Staircase","Elevator","Ramp",
    # Equipment
    "Printer","Whiteboard","Plant","TV","ReceptionDesk","WaterCooler","ACUnit",
]
