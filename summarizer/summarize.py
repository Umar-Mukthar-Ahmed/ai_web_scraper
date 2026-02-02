"""LLM-based summarization with Azure OpenAI and logging"""

import os
from tenacity import retry, stop_after_attempt, wait_exponential, retry_if_exception_type
from summarizer.azure_client import client, get_deployment_name
from utils.errors import SummarizationError
from utils.logger import get_logger

# Initialize logger
logger = get_logger(__name__)

# Define summary length configurations
SUMMARY_CONFIGS = {
    "short": {
        "max_tokens": 150,
        "instruction": "Provide a brief 2-3 sentence summary highlighting only the main point."
    },
    "medium": {
        "max_tokens": 300,
        "instruction": "Provide a comprehensive paragraph summary covering key points and main ideas."
    },
    "long": {
        "max_tokens": 500,
        "instruction": "Provide a detailed summary with multiple paragraphs covering all important aspects."
    }
}


@retry(
    stop=stop_after_attempt(3),
    wait=wait_exponential(multiplier=1, min=2, max=10),
    retry=retry_if_exception_type(Exception),
    before_sleep=lambda retry_state: logger.warning(
        f"Retry attempt {retry_state.attempt_number} after error: {retry_state.outcome.exception()}"
    )
)
def summarize_text(text: str, length: str = "medium", style: str = "both") -> dict:
    """
    Summarize text using Azure OpenAI

    Args:
        text: Text content to summarize
        length: Summary length (short/medium/long)
        style: Summary style (bullet/paragraph/both)

    Returns:
        Dictionary with bullet and paragraph summaries

    Raises:
        SummarizationError: If summarization fails
    """
    logger.info(f"Starting summarization - Length: {length}, Style: {style}")

    try:
        config = SUMMARY_CONFIGS.get(length, SUMMARY_CONFIGS["medium"])
        logger.debug(f"Using config: {config}")

        # Build style instruction
        if style == "bullet":
            style_instruction = "Format the summary as clear bullet points."
        elif style == "paragraph":
            style_instruction = "Format the summary as flowing paragraphs."
        else:  # both
            style_instruction = "Provide the summary in two formats: first as bullet points, then as a paragraph. Separate them with '---PARAGRAPH---'."

        logger.debug(f"Style instruction: {style_instruction}")

        # Truncate text to fit context window
        max_input_chars = 12000
        original_length = len(text)
        truncated_text = text[:max_input_chars]

        if original_length > max_input_chars:
            logger.warning(f"Text truncated from {original_length} to {max_input_chars} characters")
        else:
            logger.debug(f"Text length {original_length} chars - no truncation needed")

        system_prompt = """You are a professional content summarizer. 
Your summaries are clear, accurate, and capture the essence of the content.
Always maintain objectivity and focus on factual information."""

        user_prompt = f"""{config['instruction']}
{style_instruction}

Content to summarize:
{truncated_text}"""

        logger.info("Sending request to Azure OpenAI")
        logger.debug(f"Model: {get_deployment_name()}")
        logger.debug(f"Max tokens: {config['max_tokens']}")

        response = client.chat.completions.create(
            model=get_deployment_name(),
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt}
            ],
            temperature=0.3,
            max_tokens=config["max_tokens"],
            top_p=0.9
        )

        # Log API usage
        if hasattr(response, 'usage'):
            logger.info(f"API Usage - Prompt tokens: {response.usage.prompt_tokens}, "
                       f"Completion tokens: {response.usage.completion_tokens}, "
                       f"Total tokens: {response.usage.total_tokens}")

        summary_text = response.choices[0].message.content.strip()
        logger.info(f"Received summary of {len(summary_text)} characters")
        logger.debug(f"Summary preview: {summary_text[:100]}...")

        # Parse the response based on style
        if style == "both" and "---PARAGRAPH---" in summary_text:
            parts = summary_text.split("---PARAGRAPH---")
            result = {
                "bullet": parts[0].strip(),
                "paragraph": parts[1].strip()
            }
            logger.debug("Successfully parsed both bullet and paragraph formats")
        elif style == "bullet":
            result = {"bullet": summary_text, "paragraph": ""}
            logger.debug("Returning bullet format only")
        else:  # paragraph
            result = {"bullet": "", "paragraph": summary_text}
            logger.debug("Returning paragraph format only")

        logger.info("Summarization completed successfully")
        return result

    except Exception as e:
        logger.error(f"Summarization failed: {type(e).__name__}: {str(e)}", exc_info=True)
        raise SummarizationError(f"Summarization failed: {str(e)}")