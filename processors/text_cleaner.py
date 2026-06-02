"""Text cleaning module for normalizing and preparing text data."""

import re
from typing import List, Optional
from config import TEXT_CLEANING_CONFIG
from utils.logger import setup_logger

logger = setup_logger(__name__)


class TextCleaner:
    """Clean and normalize text data."""
    
    def __init__(self, config: Optional[dict] = None):
        """Initialize the text cleaner.
        
        Args:
            config: Configuration dictionary for cleaning options
        """
        self.config = config or TEXT_CLEANING_CONFIG
    
    def clean_text(self, text: str) -> str:
        """Perform all cleaning operations on text.
        
        Args:
            text: Text to clean
            
        Returns:
            Cleaned text
        """
        if not text:
            return ""
        
        # Remove URLs
        if self.config.get("remove_urls"):
            text = self._remove_urls(text)
        
        # Remove emails (optional)
        if self.config.get("remove_emails"):
            text = self._remove_emails(text)
        
        # Remove special characters
        if self.config.get("remove_special_chars"):
            text = self._remove_special_chars(text)
        
        # Convert to lowercase
        if self.config.get("convert_to_lowercase"):
            text = text.lower()
        
        # Remove extra whitespace
        if self.config.get("remove_extra_whitespace"):
            text = self._remove_extra_whitespace(text)
        
        return text.strip()
    
    def _remove_urls(self, text: str) -> str:
        """Remove URLs from text.
        
        Args:
            text: Input text
            
        Returns:
            Text without URLs
        """
        url_pattern = r'http[s]?://(?:[a-zA-Z]|[0-9]|[$-_@.&+]|[!*\(\),]|(?:%[0-9a-fA-F][0-9a-fA-F]))+'
        return re.sub(url_pattern, '', text)
    
    def _remove_emails(self, text: str) -> str:
        """Remove email addresses from text.
        
        Args:
            text: Input text
            
        Returns:
            Text without email addresses
        """
        email_pattern = r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}'
        return re.sub(email_pattern, '', text)
    
    def _remove_special_chars(self, text: str) -> str:
        """Remove special characters while keeping alphanumeric and spaces.
        
        Args:
            text: Input text
            
        Returns:
            Text with special characters removed
        """
        # Keep alphanumeric, spaces, hyphens, and common punctuation
        text = re.sub(r'[^a-zA-Z0-9\s\-\.,\'()]', ' ', text)
        return text
    
    def _remove_extra_whitespace(self, text: str) -> str:
        """Remove extra whitespace and normalize spacing.
        
        Args:
            text: Input text
            
        Returns:
            Text with normalized whitespace
        """
        # Replace multiple spaces with single space
        text = re.sub(r'\s+', ' ', text)
        # Replace multiple newlines with single newline
        text = re.sub(r'\n+', '\n', text)
        return text.strip()
    
    def tokenize(self, text: str) -> List[str]:
        """Tokenize text into words.
        
        Args:
            text: Input text
            
        Returns:
            List of tokens
        """
        # Simple tokenization by splitting on whitespace
        return text.split()
    
    def clean_and_tokenize(self, text: str) -> List[str]:
        """Clean text and then tokenize.
        
        Args:
            text: Input text
            
        Returns:
            List of cleaned tokens
        """
        cleaned = self.clean_text(text)
        return self.tokenize(cleaned)
