"""Custom exception classes for the application"""

class FetchError(Exception):
    """Raised when webpage fetching fails"""
    pass

class ValidationError(Exception):
    """Raised when content validation fails"""
    pass

class SummarizationError(Exception):
    """Raised when summarization fails"""
    pass