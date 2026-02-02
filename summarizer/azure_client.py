"""Azure OpenAI client configuration with logging"""

import os
from dotenv import load_dotenv
from openai import AzureOpenAI
from utils.logger import get_logger

# Initialize logger
logger = get_logger(__name__)

# Load environment variables
load_dotenv()

logger.info("Loading Azure OpenAI configuration from environment")

# Validate required environment variables
required_vars = [
    "AZURE_OPENAI_ENDPOINT",
    "AZURE_OPENAI_API_KEY",
    "AZURE_OPENAI_DEPLOYMENT_NAME",
    "AZURE_OPENAI_API_VERSION"
]

missing_vars = [var for var in required_vars if not os.getenv(var)]
if missing_vars:
    error_msg = f"Missing required environment variables: {', '.join(missing_vars)}"
    logger.critical(error_msg)
    raise ValueError(error_msg)

logger.info("All required environment variables found")

# Log configuration (without sensitive data)
endpoint = os.getenv("AZURE_OPENAI_ENDPOINT")
deployment = os.getenv("AZURE_OPENAI_DEPLOYMENT_NAME")
api_version = os.getenv("AZURE_OPENAI_API_VERSION")

logger.info(f"Azure OpenAI Endpoint: {endpoint}")
logger.info(f"Deployment Name: {deployment}")
logger.info(f"API Version: {api_version}")

# Initialize Azure OpenAI client
try:
    client = AzureOpenAI(
        api_key=os.getenv("AZURE_OPENAI_API_KEY"),
        api_version=api_version,
        azure_endpoint=endpoint
    )
    logger.info("Azure OpenAI client initialized successfully")
except Exception as e:
    logger.critical(f"Failed to initialize Azure OpenAI client: {e}", exc_info=True)
    raise


def get_deployment_name() -> str:
    """Get the deployment name from environment"""
    return deployment