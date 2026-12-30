"""Tests for the cellartracker command."""

import contextlib
import io
from unittest import mock

import requests

from cellartracker import cli

from .test_cellartracker import (
    PASSWORD,
    USERNAME,
    CellarTrackerTestCase,
    load_fixture,
)


class TestCli(CellarTrackerTestCase):
    """Tests for cli.main."""

    def run_cli(self, *args):
        """Run the command with ``args``; return its status and output."""
        stdout, stderr = io.StringIO(), io.StringIO()
        argv = ["cellartracker", *args]
        with mock.patch("sys.argv", argv), \
                contextlib.redirect_stdout(stdout), \
                contextlib.redirect_stderr(stderr):
            status = cli.main()
        return status, stdout.getvalue(), stderr.getvalue()

    def test_default_table_and_format(self):
        """Without options, print the List table as tab-separated data."""
        export = load_fixture("list.tsv")
        matcher = self.mock_export("List", text=export)

        status, stdout, _ = self.run_cli("-u", USERNAME, "-p", PASSWORD)

        self.assertEqual(0, status)
        self.assertEqual(export + "\n", stdout)
        self.assertTrue(matcher.called_once)

    def test_table_and_format(self):
        """--table and --format select the export, printed as returned."""
        matcher = self.mock_export("Inventory", "csv", text="iWine,Wine")

        status, stdout, _ = self.run_cli(
            "--username", USERNAME, "--password", PASSWORD,
            "--table", "Inventory", "--format", "csv")

        self.assertEqual(0, status)
        self.assertEqual("iWine,Wine\n", stdout)
        self.assertTrue(matcher.called_once)

    def test_invalid_credentials(self):
        """Refused credentials exit with status 1."""
        self.mock_export("List", text=load_fixture("not_logged.html"))

        status, _, _ = self.run_cli("-u", USERNAME, "-p", PASSWORD)

        self.assertEqual(1, status)

    def test_connection_error(self):
        """A failed request exits with status 1."""
        self.mock_export("List", exc=requests.exceptions.ConnectTimeout)

        status, _, _ = self.run_cli("-u", USERNAME, "-p", PASSWORD)

        self.assertEqual(1, status)

    def test_invalid_arguments(self):
        """Missing credentials or unknown choices exit with status 2."""
        for args in [
            (),
            ("-u", USERNAME),
            ("-u", USERNAME, "-p", PASSWORD, "-t", "Unknown"),
            ("-u", USERNAME, "-p", PASSWORD, "-f", "json"),
        ]:
            with self.subTest(args=args):
                with self.assertRaises(SystemExit) as context:
                    self.run_cli(*args)

                self.assertEqual(2, context.exception.code)
        self.assertFalse(self.mock.called)
