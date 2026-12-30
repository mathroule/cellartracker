"""Read data from CellarTracker.

The :class:`CellarTracker` class downloads the tables offered by the
CellarTracker data export (``xlquery.asp``) and parses them into Python
lists of dicts.
"""
import csv
import logging

from io import StringIO

from .client import CellarTrackerClient
from .enum import CellarTrackerFormat, CellarTrackerTable

_LOGGER = logging.getLogger(__name__)


class CellarTracker(object):
    """Read-only access to a CellarTracker account.

    Each ``get_*`` method downloads one export table and returns it as a
    list of dicts, one per row, keyed by the table's column names. All
    values are strings, as returned by CellarTracker. A table with no rows
    returns an empty list.

    Every ``get_*`` method makes one HTTP request and raises
    :class:`~cellartracker.errors.AuthenticationError` if the credentials
    are refused, or :class:`~cellartracker.errors.CannotConnect` if
    CellarTracker cannot be reached.

    :param username: CellarTracker handle (user name)
    :param password: CellarTracker password

    Example::

        from cellartracker import cellartracker

        client = cellartracker.CellarTracker(username, password)
        for wine in client.get_list():
            print(wine["Vintage"], wine["Wine"], wine["Quantity"])
    """

    def __init__(self, username: str, password: str):
        self.client = CellarTrackerClient(username, password)

    def get_list(self) -> list[dict[str, str]]:
        """Get the wine list: one row per wine, with quantities.

        Columns include ``iWine``, ``Vintage``, ``Wine``, ``Quantity``,
        ``Pending``, ``Location``, ``Bin``, ``Size``, ``Price``,
        ``Valuation``, ``Producer``, ``Varietal``, ``Country``, ``Region``,
        ``BeginConsume`` and ``EndConsume``, plus one column per critic
        score (``WA``, ``WS``, ``CT``, ...).
        """
        return self._get_data(table=CellarTrackerTable.List)

    def get_inventory(self) -> list[dict[str, str]]:
        """Get the inventory: one row per bottle, including pending ones.

        Columns include ``iWine``, ``Barcode``, ``Location``, ``Bin``,
        ``Size``, ``Price``, ``Valuation``, ``StoreName``,
        ``PurchaseDate``, ``BottleNote``, ``Vintage``, ``Wine``,
        ``Producer``, ``Varietal``, ``Country``, ``Region``,
        ``BeginConsume`` and ``EndConsume``, plus one column per critic
        score (``WA``, ``WS``, ``CT``, ...).
        """
        return self._get_data(table=CellarTrackerTable.Inventory)

    def get_notes(self) -> list[dict[str, str]]:
        """Get your tasting notes (the ``Notes`` table)."""
        return self._get_data(table=CellarTrackerTable.Notes)

    def get_private_notes(self) -> list[dict[str, str]]:
        """Get your private notes (the ``PrivateNotes`` table)."""
        return self._get_data(table=CellarTrackerTable.PrivateNotes)

    def get_purchase(self) -> list[dict[str, str]]:
        """Get the purchase history: one row per purchase.

        Columns include ``iWine``, ``iPurchase``, ``PurchaseDate``,
        ``DeliveryDate``, ``StoreName``, ``Price``, ``Quantity``,
        ``Remaining``, ``OrderNumber``, ``Delivered``, ``Size``,
        ``Vintage``, ``Wine`` and ``Producer``.
        """
        return self._get_data(table=CellarTrackerTable.Purchase)

    def get_pending(self) -> list[dict[str, str]]:
        """Get pending purchases, not yet delivered.

        Same columns as :meth:`get_purchase`.
        """
        return self._get_data(table=CellarTrackerTable.Pending)

    def get_consumed(self) -> list[dict[str, str]]:
        """Get the consumption history: one row per bottle consumed.

        Columns include ``iConsumed``, ``iWine``, ``Consumed`` (date),
        ``ShortType`` (how it was consumed, e.g. ``Drank``), ``Size``,
        ``Price``, ``Value``, ``ConsumptionNote``, ``Location``, ``Bin``,
        ``Vintage``, ``Wine``, ``Type`` and ``Varietal``.
        """
        return self._get_data(table=CellarTrackerTable.Consumed)

    def get_availability(self) -> list[dict[str, str]]:
        """Get the drinking availability report.

        Columns include ``iWine``, ``Available``, ``Inventory``,
        ``Vintage``, ``Wine``, ``Producer``, ``Type``, ``Color``,
        ``Varietal``, ``BeginConsume`` and ``EndConsume``, plus the
        drinking window given by each critic (``WABegin``, ``WAEnd``, ...).
        """
        return self._get_data(table=CellarTrackerTable.Availability)

    def get_tag(self) -> list[dict[str, str]]:
        """Get your wine tags and wish lists (the ``Tag`` table)."""
        return self._get_data(table=CellarTrackerTable.Tag)

    def get_pro_review(self) -> list[dict[str, str]]:
        """Get professional reviews (the ``ProReview`` table)."""
        return self._get_data(table=CellarTrackerTable.ProReview)

    def get_bottles(self) -> list[dict[str, str]]:
        """Get one row per bottle: pending, in the cellar or consumed.

        ``BottleState`` is ``1`` for a bottle in the cellar, ``0`` for a
        consumed bottle and ``-1`` for a pending one.

        Columns include ``BottleState``, ``iWine``, ``Vintage``, ``Wine``,
        ``Quantity``, ``BottleSize``, ``Location``, ``Bin``, ``Store``,
        ``PurchaseDate``, ``DeliveryDate``, ``BottleCost``,
        ``ConsumptionDate``, ``ShortType`` and ``ConsumptionNote``.
        """
        return self._get_data(table=CellarTrackerTable.Bottles)

    def get_food_tag(self) -> list[dict[str, str]]:
        """Get your food tags (the ``FoodTag`` table)."""
        return self._get_data(table=CellarTrackerTable.FoodTag)

    def _get_data(self, table: CellarTrackerTable) -> list[dict[str, str]]:
        """Download ``table`` as tab-separated text and parse it."""
        return _parse_data(
            self.client.get(table=table, format=CellarTrackerFormat.tab)
        )


def _parse_data(data: str) -> list[dict[str, str]]:
    """Parse tab-separated export data into a list of dicts."""
    reader = csv.DictReader(StringIO(data), dialect="excel-tab")
    results = []
    for row in reader:
        result = {}
        for key, value in row.items():
            result[key] = value

        results.append(result)

    return results
