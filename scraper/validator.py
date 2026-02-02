"""Content validation logic with logging"""

from utils.errors import ValidationError
from utils.logger import get_logger

# Initialize logger
logger = get_logger(__name__)

MIN_LENGTH = 200  # Minimum characters for valid content
MAX_LENGTH = 50000  # Maximum characters to prevent overload


def validate_content(text: str) -> None:
    """
    Validate extracted content meets requirements

    Args:
        text: Extracted text content

    Raises:
        ValidationError: If content is invalid
    """
    logger.info("Starting content validation")

    if not text:
        logger.error("Validation failed: No content extracted")
        raise ValidationError("No content extracted from webpage")

    text_length = len(text)
    logger.debug(f"Content length: {text_length} characters")

    if text_length < MIN_LENGTH:
        logger.warning(f"Content too short: {text_length} chars (min: {MIN_LENGTH})")
        raise ValidationError(
            f"Content too short ({text_length} chars). Minimum required: {MIN_LENGTH} chars"
        )

    if text_length > MAX_LENGTH:
        logger.warning(f"Content too long: {text_length} chars (max: {MAX_LENGTH})")
        raise ValidationError(
            f"Content too long ({text_length} chars). Maximum allowed: {MAX_LENGTH} chars"
        )

    # Check if content is not just gibberish
    word_count = len(text.split())
    logger.debug(f"Word count: {word_count}")

    if word_count < 50:
        logger.warning(f"Too few words: {word_count} (min: 50)")
        raise ValidationError(f"Content has too few words ({word_count}). Minimum: 50 words")

    logger.info(f"Validation passed - {text_length} chars, {word_count} words")