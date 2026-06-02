"""Document processing module for reading resume and job description files."""

import json
from pathlib import Path
from typing import Dict, Optional
from utils.logger import setup_logger
from utils.validators import validate_file_path

try:
    from PyPDF2 import PdfReader
except ImportError:
    PdfReader = None

try:
    from docx import Document
except ImportError:
    Document = None


logger = setup_logger(__name__)


class DocumentProcessor:
    """Process documents in various formats (PDF, DOCX, TXT)."""
    
    def __init__(self):
        """Initialize the document processor."""
        self.supported_formats = [".pdf", ".docx", ".doc", ".txt"]
    
    def extract_text(self, file_path: Path) -> Optional[str]:
        """Extract text from a document file.
        
        Args:
            file_path: Path to the document file
            
        Returns:
            Extracted text or None if extraction fails
        """
        if not validate_file_path(file_path, self.supported_formats):
            logger.error(f"Invalid file path or format: {file_path}")
            return None
        
        file_extension = file_path.suffix.lower()
        
        try:
            if file_extension == ".pdf":
                return self._extract_from_pdf(file_path)
            elif file_extension in [".docx", ".doc"]:
                return self._extract_from_docx(file_path)
            elif file_extension == ".txt":
                return self._extract_from_txt(file_path)
        except Exception as e:
            logger.error(f"Error extracting text from {file_path}: {str(e)}")
            return None
        
        return None
    
    def _extract_from_pdf(self, file_path: Path) -> Optional[str]:
        """Extract text from PDF file.
        
        Args:
            file_path: Path to PDF file
            
        Returns:
            Extracted text or None
        """
        if PdfReader is None:
            logger.error("PyPDF2 not installed. Cannot extract from PDF.")
            return None
        
        try:
            with open(file_path, 'rb') as file:
                pdf_reader = PdfReader(file)
                text = ""
                for page in pdf_reader.pages:
                    text += page.extract_text()
                return text.strip()
        except Exception as e:
            logger.error(f"Error reading PDF {file_path}: {str(e)}")
            return None
    
    def _extract_from_docx(self, file_path: Path) -> Optional[str]:
        """Extract text from DOCX file.
        
        Args:
            file_path: Path to DOCX file
            
        Returns:
            Extracted text or None
        """
        if Document is None:
            logger.error("python-docx not installed. Cannot extract from DOCX.")
            return None
        
        try:
            doc = Document(file_path)
            text = ""
            for paragraph in doc.paragraphs:
                text += paragraph.text + "\n"
            return text.strip()
        except Exception as e:
            logger.error(f"Error reading DOCX {file_path}: {str(e)}")
            return None
    
    def _extract_from_txt(self, file_path: Path) -> Optional[str]:
        """Extract text from TXT file.
        
        Args:
            file_path: Path to TXT file
            
        Returns:
            Extracted text or None
        """
        try:
            with open(file_path, 'r', encoding='utf-8') as file:
                return file.read().strip()
        except UnicodeDecodeError:
            try:
                with open(file_path, 'r', encoding='latin-1') as file:
                    return file.read().strip()
            except Exception as e:
                logger.error(f"Error reading TXT {file_path}: {str(e)}")
                return None
    
    def batch_extract_texts(self, directory: Path) -> Dict[str, str]:
        """Extract text from all supported files in a directory.
        
        Args:
            directory: Path to directory containing files
            
        Returns:
            Dictionary with filenames as keys and extracted texts as values
        """
        texts = {}
        
        if not directory.exists():
            logger.warning(f"Directory does not exist: {directory}")
            return texts
        
        for file_path in directory.iterdir():
            if file_path.suffix.lower() in self.supported_formats:
                text = self.extract_text(file_path)
                if text:
                    texts[file_path.name] = text
                    logger.info(f"Successfully extracted text from {file_path.name}")
        
        return texts
