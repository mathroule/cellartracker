"""Command line interface for CellarTracker."""
import argparse
import sys

from .cellartracker import CellarTracker
from .enum import CellarTrackerFormat, CellarTrackerTable


def main():
    """Print one CellarTracker export table to standard output."""
    parser = argparse.ArgumentParser(
        description='Export your data from CellarTracker.',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=(
            'examples:\n'
            '  cellartracker -u HANDLE -p PASSWORD\n'
            '  cellartracker -u HANDLE -p PASSWORD -t Inventory -f csv\n'
        ),
    )
    parser.add_argument('-u', '--username',
                        required=True,
                        help='CellarTracker handle (user name)')
    parser.add_argument('-p', '--password',
                        required=True,
                        help='CellarTracker password')
    parser.add_argument('-t', '--table',
                        required=False,
                        help='table to export (default: %(default)s)',
                        choices=CellarTrackerTable.__members__,
                        default=CellarTrackerTable.List.value)
    parser.add_argument('-f', '--format',
                        required=False,
                        help='output format (default: %(default)s)',
                        choices=CellarTrackerFormat.__members__,
                        default=CellarTrackerFormat.tab.value)
    args = parser.parse_args()

    try:
        cellartracker = CellarTracker(args.username, args.password)
        response = cellartracker.client.get(
            table=CellarTrackerTable[args.table],
            format=CellarTrackerFormat[args.format])
        print(response)
        return 0
    except BaseException as exp:
        print(exp)
        return 1


if __name__ == "__main__":
    sys.exit(main())  # pragma: no cover
