"""Validation utilities."""

import json
from pathlib import Path
from typing import Any, Dict, List, Optional


def validate_file_path(file_path: Path, required_format: Optional[List[str]] = None) -> bool:
    """Validate if file exists and has correct format.
    
    Args:
        file_path: Path to the file
        required_format: List of allowed file extensions (e.g., ['.pdf', '.docx'])
        
    Returns:
        True if file is valid, False otherwise
    """
    if not file_path.exists():
        return False
    
    if required_format:
        return file_path.suffix.lower() in [fmt.lower() for fmt in required_format]
    
    return True


def validate_json_structure(data: Dict[str, Any], required_keys: List[str]) -> bool:
    """Validate if dictionary contains all required keys.
    
    Args:
        data: Dictionary to validate
        required_keys: List of required keys
        
    Returns:
        True if all required keys present, False otherwise
    """
    return all(key in data for key in required_keys)


def validate_score(score: float) -> bool:
    """Validate if score is between 0 and 1.
    
    Args:
        score: Score value to validate
        
    Returns:
        True if score is valid, False otherwise
    """
    return 0.0 <= score <= 1.0


def validate_text_not_empty(text: str) -> bool:
    """Validate if text is not empty after stripping.
    
    Args:
        text: Text to validate
        
    Returns:
        True if text is not empty, False otherwise
    """
    return bool(text.strip())
