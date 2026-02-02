"""Backend CLI entry point with comprehensive logging"""

import uuid
from scraper.fetcher import fetch_webpage
from scraper.cleaner import clean_html
from scraper.validator import validate_content
from summarizer.summarize import summarize_text
from models.output_model import SummaryOutput
from utils.errors import FetchError, ValidationError, SummarizationError
from utils.logger import get_logger, log_request_start, log_request_end

# Initialize logger
logger = get_logger(__name__)


def run_scraper(url: str, length: str = "medium", style: str = "both") -> SummaryOutput:
    """
    Main orchestration function with full logging

    Args:
        url: Target webpage URL
        length: Summary length
        style: Summary style

    Returns:
        SummaryOutput model with results
    """
    # Generate unique request ID for tracking
    request_id = str(uuid.uuid4())[:8]

    logger.info("="*70)
    logger.info(f"NEW SCRAPING REQUEST [{request_id}]")
    logger.info("="*70)
    log_request_start(url, request_id)
    logger.info(f"Parameters - Length: {length}, Style: {style}")

    try:
        # Step 1: Fetch webpage
        logger.info(f"[{request_id}] STEP 1: Fetching webpage")
        html = fetch_webpage(url)
        logger.info(f"[{request_id}] ✓ Fetch completed")

        # Step 2: Clean HTML and extract text
        logger.info(f"[{request_id}] STEP 2: Cleaning HTML")
        text, title = clean_html(html)
        logger.info(f"[{request_id}] ✓ Cleaning completed")

        # Step 3: Validate content
        logger.info(f"[{request_id}] STEP 3: Validating content")
        validate_content(text)
        logger.info(f"[{request_id}] ✓ Validation passed")

        word_count = len(text.split())
        logger.info(f"[{request_id}] Extracted {word_count:,} words from '{title}'")

        # Step 4: Summarize with LLM
        logger.info(f"[{request_id}] STEP 4: Generating AI summary")
        summaries = summarize_text(text, length=length, style=style)
        logger.info(f"[{request_id}] ✓ Summary generated")

        # Combine summaries
        if style == "both":
            final_summary = f"**Bullet Points:**\n{summaries['bullet']}\n\n**Paragraph:**\n{summaries['paragraph']}"
        else:
            final_summary = summaries.get('bullet') or summaries.get('paragraph')

        # Step 5: Create structured output
        output = SummaryOutput(
            url=url,
            title=title,
            summary=final_summary,
            word_count=word_count,
            summary_length=length,
            status="success"
        )

        log_request_end(url, success=True, request_id=request_id)
        logger.info(f"[{request_id}] REQUEST COMPLETED SUCCESSFULLY")
        logger.info("="*70)

        return output

    except FetchError as e:
        logger.error(f"[{request_id}] Fetch error: {e}")
        log_request_end(url, success=False, request_id=request_id)
        return SummaryOutput(
            url=url, title="Error", summary="", word_count=0,
            summary_length=length, status="error", error=str(e)
        )

    except ValidationError as e:
        logger.error(f"[{request_id}] Validation error: {e}")
        log_request_end(url, success=False, request_id=request_id)
        return SummaryOutput(
            url=url, title="Error", summary="", word_count=0,
            summary_length=length, status="error", error=str(e)
        )

    except SummarizationError as e:
        logger.error(f"[{request_id}] Summarization error: {e}")
        log_request_end(url, success=False, request_id=request_id)
        return SummaryOutput(
            url=url, title="Error", summary="", word_count=0,
            summary_length=length, status="error", error=str(e)
        )

    except Exception as e:
        logger.critical(f"[{request_id}] Unexpected error: {e}", exc_info=True)
        log_request_end(url, success=False, request_id=request_id)
        return SummaryOutput(
            url=url, title="Error", summary="", word_count=0,
            summary_length=length, status="error", error=f"Unexpected error: {str(e)}"
        )


if __name__ == "__main__":
    logger.info("Starting CLI test mode")

    # Test the scraper
    test_url = "https://en.wikipedia.org/wiki/Artificial_intelligence"
    logger.info(f"Test URL: {test_url}")

    result = run_scraper(test_url, length="medium", style="both")

    print("\n" + "="*60)
    print("RESULT:")
    print("="*60)
    print(result.model_dump_json(indent=2))

    logger.info("CLI test completed")