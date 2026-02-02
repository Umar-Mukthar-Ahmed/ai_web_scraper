"""HTTP fetching logic with error handling and logging"""

import requests
from utils.errors import FetchError
from utils.logger import get_logger

# Initialize logger for this module
logger = get_logger(__name__)


def fetch_webpage(url: str, timeout: int = 15) -> str:
    """
    Fetch webpage content via HTTP GET request

    Args:
        url: Target webpage URL
        timeout: Request timeout in seconds

    Returns:
        Raw HTML content as string

    Raises:
        FetchError: If request fails
    """
    logger.info(f"Attempting to fetch URL: {url}")
    logger.debug(f"Fetch parameters - Timeout: {timeout}s")

    try:
        # Add headers to avoid bot detection
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        }

        logger.debug(f"Request headers: {headers}")

        response = requests.get(url, timeout=timeout, headers=headers)
        response.raise_for_status()  # Raise exception for 4xx/5xx status codes

        content_length = len(response.text)
        logger.info(f"Successfully fetched {content_length} characters from {url}")
        logger.debug(f"Response status code: {response.status_code}")
        logger.debug(f"Response headers: {dict(response.headers)}")

        return response.text

    except requests.exceptions.Timeout as e:
        logger.error(f"Timeout error for URL {url}: {e}")
        raise FetchError(f"Request timeout after {timeout} seconds")

    except requests.exceptions.ConnectionError as e:
        logger.error(f"Connection error for URL {url}: {e}")
        raise FetchError("Failed to connect to the URL. Check your internet connection.")

    except requests.exceptions.HTTPError as e:
        logger.error(f"HTTP error for URL {url}: {e} (Status: {e.response.status_code})")
        raise FetchError(f"HTTP error occurred: {e}")

    except requests.exceptions.RequestException as e:
        logger.error(f"Request exception for URL {url}: {e}")
        raise FetchError(f"Failed to fetch webpage: {e}")