"""Pydantic models for structured output"""

from pydantic import BaseModel, HttpUrl
from typing import Optional


class SummaryOutput(BaseModel):
    """Structured output model for summarization results"""

    url: str
    title: str
    summary: str
    word_count: int
    summary_length: str
    status: str = "success"
    error: Optional[str] = None

    class Config:
        json_schema_extra = {
            "example": {
                "url": "https://example.com",
                "title": "Example Page",
                "summary": "This is a summary...",
                "word_count": 1500,
                "summary_length": "medium",
                "status": "success"
            }
        }