"""Shared ESI client for Corp Tools Doctrine Checker."""

# Standard Library
import logging
from pathlib import Path

# Alliance Auth
from allianceauth.services.hooks import get_extension_logger
from esi.openapi_clients import ESIClientProvider

# AA CorpTools Doctrine
from corptools_doctrine import (
    __app_name_useragent__,
    __esi_compatibility_date__,
    __github_url__,
    __operations__,
    __title__,
    __version__,
)

spec_file = Path(__file__).parent / f"openapi_{__esi_compatibility_date__}.json"
esi = ESIClientProvider(
    compatibility_date=__esi_compatibility_date__,
    ua_appname=__app_name_useragent__,
    ua_version=__version__,
    ua_url=__github_url__,
    operations=__operations__,
    spec_file=spec_file,
)


class AppLogger(logging.LoggerAdapter):
    """
    Custom logger adapter that adds a prefix to log messages.

    Taken from the `allianceauth-app-utils` package.
    Credits to: Erik Kalkoken
    """

    def __init__(self, my_logger, prefix):
        """
        Initializes the AppLogger with a logger and a prefix.

        :param my_logger: Logger instance
        :type my_logger: logging.Logger
        :param prefix: Prefix string to add to log messages
        :type prefix: str
        """

        super().__init__(my_logger, {})

        self.prefix = prefix
        my_logger.addFilter(self.set_module_name)

    @staticmethod
    def set_module_name(record):
        """
        Names the log entry after the calling module, e.g. `corptools_doctrine.tasks`.

        :param record: Log record
        :type record: logging.LogRecord
        :return: Always True, the record is never dropped
        :rtype: bool
        """
        package = Path(__file__).parent
        path = Path(record.pathname)
        if path.is_relative_to(package):
            parts = path.relative_to(package).with_suffix("").parts
            record.name = ".".join((package.name, *parts))
        return True

    def process(self, msg, kwargs):
        """
        Prepares the log message by adding the prefix.

        :param msg: Original log message
        :type msg: str
        :param kwargs: Additional keyword arguments for logging
        :type kwargs: dict
        :return: Tuple of modified message and kwargs
        :rtype: tuple
        """
        return f"[{self.prefix}] {msg}", kwargs


logger = AppLogger(my_logger=get_extension_logger(__name__), prefix=__title__)
