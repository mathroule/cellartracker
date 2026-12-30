"""Tests for the CellarTrackerClient class."""

from cellartracker.client import CellarTrackerClient
from cellartracker.enum import CellarTrackerFormat, CellarTrackerTable

from .test_cellartracker import PASSWORD, USERNAME, CellarTrackerTestCase


class TestCellarTrackerClient(CellarTrackerTestCase):
    """Tests for CellarTrackerClient.get."""

    def setUp(self):
        super().setUp()
        self.client = CellarTrackerClient(username=USERNAME, password=PASSWORD)

    def test_get_returns_raw_response(self):
        """get() requests the given format and returns the body unparsed."""
        for export_format in CellarTrackerFormat:
            with self.subTest(format=export_format.value):
                matcher = self.mock_export(
                    "Inventory", export_format.value, text="raw export")

                response = self.client.get(
                    table=CellarTrackerTable.Inventory, format=export_format)

                self.assertEqual("raw export", response)
                self.assertTrue(matcher.called_once)
