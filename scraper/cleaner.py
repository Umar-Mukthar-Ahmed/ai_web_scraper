"""HTML cleaning and text extraction with logging"""

from bs4 import BeautifulSoup
import re
from utils.logger import get_logger

# Initialize logger
logger = get_logger(__name__)


def clean_html(html: str) -> tuple[str, str]:
    """
    Clean HTML and extract meaningful text

    Args:
        html: Raw HTML content

    Returns:
        Tuple of (cleaned_text, page_title)
    """
    logger.info("Starting HTML cleaning process")
    logger.debug(f"Input HTML length: {len(html)} characters")

    try:
        soup = BeautifulSoup(html, "html.parser")
        logger.debug("HTML parsed successfully with BeautifulSoup")

        # Extract title
        title_tag = soup.find('title')
        page_title = title_tag.get_text().strip() if title_tag else "No Title Found"
        logger.info(f"Extracted page title: {page_title}")

        # Count tags before removal
        script_tags = len(soup.find_all("script"))
        style_tags = len(soup.find_all("style"))
        logger.debug(f"Found {script_tags} script tags and {style_tags} style tags to remove")

        # Remove unwanted tags
        removed_tags = 0
        for tag in soup(["script", "style", "noscript", "iframe", "nav", "footer", "header"]):
            tag.decompose()
            removed_tags += 1

        logger.debug(f"Removed {removed_tags} unwanted tags")

        # Extract text
        text = soup.get_text(separator=" ", strip=True)
        logger.debug(f"Extracted raw text length: {len(text)} characters")

        # Clean whitespace
        text = re.sub(r'\s+', ' ', text)
        text = text.strip()

        word_count = len(text.split())
        logger.info(f"Cleaning complete - Final text: {len(text)} chars, {word_count} words")

        return text, page_title

    except Exception as e:
        logger.error(f"Error during HTML cleaning: {e}", exc_info=True)
        raise