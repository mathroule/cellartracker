"""Enum for CellarTracker."""

from enum import Enum


class CellarTrackerFormat(Enum):
    """Formats the CellarTracker data export can return."""

    html = "html"
    xml = "xml"
    tab = "tab"
    csv = "csv"


class CellarTrackerTable(Enum):
    """Tables the CellarTracker data export can return."""

    List = "List"
    Inventory = "Inventory"
    Notes = "Notes"
    PrivateNotes = "PrivateNotes"
    Purchase = "Purchase"
    Pending = "Pending"
    Consumed = "Consumed"
    Availability = "Availability"
    Tag = "Tag"
    ProReview = "ProReview"
    Bottles = "Bottles"
    FoodTag = "FoodTag"
