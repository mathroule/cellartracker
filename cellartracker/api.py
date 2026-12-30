"""HTTP access to the CellarTracker data export."""
import logging
import requests

from .const import BASE_URL, NOT_LOGGED_REPONSE
from .errors import AuthenticationError, CannotConnect

_LOGGER = logging.getLogger(__name__)


class CellarTrackerAPI(object):
    """Send requests to the CellarTracker data export."""

    def __init__(self):
        """Initialize the client object."""
        self._data = {}

    def execute(self, url=BASE_URL, params={}):
        """Send a GET request and return the response body.

        :raises AuthenticationError: if CellarTracker reports that the
            credentials are not valid
        :raises CannotConnect: if the request fails
        """
        try:
            _LOGGER.info("Connecting to %s", url)

            reponse = requests.get(url, params)

            if reponse.text.__contains__(NOT_LOGGED_REPONSE):
                _LOGGER.error("Credentials for CellarTracker are not valid")
                raise AuthenticationError

            _LOGGER.info("Successfully connected to %s", url)
            return reponse.text
        except requests.exceptions.RequestException:
            _LOGGER.error("Failed to connected to %s", url)
            raise CannotConnect
