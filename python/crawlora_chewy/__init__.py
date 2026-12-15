"""Typed Chewy client for the Crawlora hosted API."""

from .platform import ChewyClient, AsyncChewyClient
from .client import CrawloraClientError, CrawloraError, CrawloraNetworkError, CrawloraServerError
from .operations import OPERATION_COUNT, OPERATION_IDS, PLATFORM

Client = ChewyClient
AsyncClient = AsyncChewyClient
__version__ = '0.1.0'
DISPLAY_NAME = 'Chewy'
PLATFORM = 'chewy'
CONTRACT_REVISION = 'sha256:8ed67ef871f99713c14badab68b91da3f87864f7f60de631daa01370ea10029b'

__all__ = [
    "ChewyClient", "AsyncChewyClient", "Client", "AsyncClient",
    "CrawloraError", "CrawloraClientError", "CrawloraServerError", "CrawloraNetworkError",
    "DISPLAY_NAME", "PLATFORM", "CONTRACT_REVISION", "OPERATION_COUNT", "OPERATION_IDS", "__version__",
]
