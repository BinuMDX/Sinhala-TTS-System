"""
File Operations Module
Handles file loading and saving operations for the Sinhala TTS application
"""

import os
from typing import Optional, Tuple
from config import DEFAULT_ENCODING, SUPPORTED_TEXT_FORMATS, SUPPORTED_AUDIO_FORMATS


class FileOperations:
    @staticmethod
    def load_text_file(file_path: str, encoding: str = DEFAULT_ENCODING) -> Tuple[bool, str, str]:
        """
        Load text content from a file
        
        Args:
            file_path (str): Path to the text file
            encoding (str): File encoding (default: utf-8)
            
        Returns:
            Tuple[bool, str, str]: (success, content, error_message)
        """
        if not file_path:
            return False, "", "No file path provided"
        
        if not os.path.exists(file_path):
            return False, "", f"File not found: {file_path}"
        
        try:
            with open(file_path, 'r', encoding=encoding) as file:
                content = file.read()
            return True, content, ""
        except UnicodeDecodeError as e:
            # Try with different encodings
            for alt_encoding in ['utf-8-sig', 'latin1', 'cp1252']:
                if alt_encoding != encoding:
                    try:
                        with open(file_path, 'r', encoding=alt_encoding) as file:
                            content = file.read()
                        return True, content, f"File loaded with {alt_encoding} encoding"
                    except UnicodeDecodeError:
                        continue
            return False, "", f"Unable to decode file with any supported encoding: {e}"
        except Exception as e:
            return False, "", f"Error reading file: {e}"
    
    @staticmethod
    def save_text_file(file_path: str, content: str, encoding: str = DEFAULT_ENCODING) -> Tuple[bool, str]:
        """
        Save text content to a file
        
        Args:
            file_path (str): Path where to save the file
            content (str): Text content to save
            encoding (str): File encoding (default: utf-8)
            
        Returns:
            Tuple[bool, str]: (success, error_message)
        """
        if not file_path:
            return False, "No file path provided"
        
        if not content:
            return False, "No content to save"
        
        try:
            # Create directory if it doesn't exist
            directory = os.path.dirname(file_path)
            if directory and not os.path.exists(directory):
                os.makedirs(directory)
            
            with open(file_path, 'w', encoding=encoding) as file:
                file.write(content)
            return True, ""
        except Exception as e:
            return False, f"Error saving file: {e}"
    
    @staticmethod
    def validate_file_path(file_path: str) -> Tuple[bool, str]:
        """
        Validate if file path is valid and accessible
        
        Args:
            file_path (str): File path to validate
            
        Returns:
            Tuple[bool, str]: (is_valid, error_message)
        """
        if not file_path:
            return False, "Empty file path"
        
        if not os.path.exists(file_path):
            return False, "File does not exist"
        
        if not os.path.isfile(file_path):
            return False, "Path is not a file"
        
        if not os.access(file_path, os.R_OK):
            return False, "File is not readable"
        
        return True, ""
    
    @staticmethod
    def get_file_info(file_path: str) -> Optional[dict]:
        """
        Get file information
        
        Args:
            file_path (str): Path to the file
            
        Returns:
            Optional[dict]: File information or None if error
        """
        try:
            if not os.path.exists(file_path):
                return None
            
            stat = os.stat(file_path)
            return {
                'name': os.path.basename(file_path),
                'size': stat.st_size,
                'modified': stat.st_mtime,
                'extension': os.path.splitext(file_path)[1].lower(),
                'directory': os.path.dirname(file_path)
            }
        except Exception:
            return None
    
    @staticmethod
    def is_supported_text_file(file_path: str) -> bool:
        """
        Check if file is a supported text format
        
        Args:
            file_path (str): File path to check
            
        Returns:
            bool: True if supported format
        """
        if not file_path:
            return False
        
        extension = os.path.splitext(file_path)[1].lower()
        supported_extensions = ['.txt', '.text', '.log']
        
        return extension in supported_extensions
    
    @staticmethod
    def is_supported_audio_file(file_path: str) -> bool:
        """
        Check if file is a supported audio format
        
        Args:
            file_path (str): File path to check
            
        Returns:
            bool: True if supported format
        """
        if not file_path:
            return False
        
        extension = os.path.splitext(file_path)[1].lower()
        supported_extensions = ['.wav', '.mp3', '.ogg']
        
        return extension in supported_extensions
    
    @staticmethod
    def get_safe_filename(filename: str) -> str:
        """
        Create a safe filename by removing invalid characters
        
        Args:
            filename (str): Original filename
            
        Returns:
            str: Safe filename
        """
        import re
        # Remove invalid characters for most filesystems
        safe_name = re.sub(r'[<>:"/\\|?*]', '_', filename)
        # Remove leading/trailing spaces and dots
        safe_name = safe_name.strip('. ')
        # Ensure it's not empty
        if not safe_name:
            safe_name = "untitled"
        return safe_name
    
    @staticmethod
    def ensure_extension(file_path: str, default_extension: str) -> str:
        """
        Ensure file has the correct extension
        
        Args:
            file_path (str): Original file path
            default_extension (str): Extension to add if missing
            
        Returns:
            str: File path with correct extension
        """
        if not file_path:
            return default_extension
        
        if not file_path.lower().endswith(default_extension.lower()):
            return file_path + default_extension
        
        return file_path