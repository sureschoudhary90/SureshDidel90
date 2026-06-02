"""Text extraction module for separating extracted texts into JSON files."""

import json
from pathlib import Path
from typing import Dict
from utils.logger import setup_logger

logger = setup_logger(__name__)


class TextExtractor:
    """Extract and organize texts into structured JSON files."""
    
    def __init__(self, output_dir: Path):
        """Initialize the text extractor.
        
        Args:
            output_dir: Directory to save extracted JSON files
        """
        self.output_dir = output_dir
        self.output_dir.mkdir(parents=True, exist_ok=True)
    
    def save_extracted_texts(self, texts: Dict[str, str], output_file: Path) -> bool:
        """Save extracted texts to a JSON file.
        
        Args:
            texts: Dictionary of filename -> text
            output_file: Path to save the JSON file
            
        Returns:
            True if successful, False otherwise
        """
        try:
            with open(output_file, 'w', encoding='utf-8') as f:
                json.dump(texts, f, indent=2, ensure_ascii=False)
            logger.info(f"Saved extracted texts to {output_file}")
            return True
        except Exception as e:
            logger.error(f"Error saving extracted texts: {str(e)}")
            return False
    
    def load_extracted_texts(self, input_file: Path) -> Dict[str, str]:
        """Load previously extracted texts from JSON file.
        
        Args:
            input_file: Path to the JSON file
            
        Returns:
            Dictionary of filename -> text
        """
        try:
            with open(input_file, 'r', encoding='utf-8') as f:
                texts = json.load(f)
            logger.info(f"Loaded extracted texts from {input_file}")
            return texts
        except Exception as e:
            logger.error(f"Error loading extracted texts: {str(e)}")
            return {}
    
    def save_structured_data(self, data: Dict, output_file: Path, pretty: bool = True) -> bool:
        """Save any structured data to JSON.
        
        Args:
            data: Data to save
            output_file: Path to save the JSON file
            pretty: Whether to pretty print JSON
            
        Returns:
            True if successful, False otherwise
        """
        try:
            with open(output_file, 'w', encoding='utf-8') as f:
                if pretty:
                    json.dump(data, f, indent=2, ensure_ascii=False)
                else:
                    json.dump(data, f, ensure_ascii=False)
            logger.info(f"Saved structured data to {output_file}")
            return True
        except Exception as e:
            logger.error(f"Error saving structured data: {str(e)}")
            return False
    
    def load_structured_data(self, input_file: Path) -> Dict:
        """Load previously saved structured data from JSON file.
        
        Args:
            input_file: Path to the JSON file
            
        Returns:
            Loaded data dictionary
        """
        try:
            with open(input_file, 'r', encoding='utf-8') as f:
                data = json.load(f)
            logger.info(f"Loaded structured data from {input_file}")
            return data
        except Exception as e:
            logger.error(f"Error loading structured data: {str(e)}")
            return {}
