"""Client for the CellarTracker data export."""
from .api import CellarTrackerAPI
from .enum import CellarTrackerFormat, CellarTrackerTable


class CellarTrackerClient(object):
    """Download raw export tables from CellarTracker.

    :param username: CellarTracker handle (user name)
    :param password: CellarTracker password
    """

    def __init__(self, username: str, password: str):
        """Initialize the client object."""
        self._api = CellarTrackerAPI()
        self._username = username
        self._password = password

    def get(self, table: CellarTrackerTable,
            format: CellarTrackerFormat) -> str:
        """Download one export table as raw text.

        :param table: the table to export
        :param format: the format CellarTracker returns it in
        :return: the response body, unparsed
        :raises AuthenticationError: if the credentials are refused
        :raises CannotConnect: if CellarTracker cannot be reached
        """
        return self._api.execute(params={
            "User": self._username,
            "Password": self._password,
            "Table": table.value,
            "Format": format.value,
            "Location": 1
        })
