"""
Text-to-Speech Engine Module
Handles TTS engine operations and audio generation
"""

import pyttsx3
import threading
from typing import Optional, List, Dict
from config import DEFAULT_SPEECH_RATE, DEFAULT_VOLUME


class TTSEngine:
    def __init__(self):
        self.engine = None
        self.is_speaking = False
        self.speech_thread = None
        self._initialize_engine()
    
    def _initialize_engine(self):
        """Initialize the TTS engine with default settings"""
        try:
            self.engine = pyttsx3.init()
            self._setup_engine_properties()
        except Exception as e:
            raise RuntimeError(f"Failed to initialize TTS engine: {e}")
    
    def _setup_engine_properties(self):
        """Configure the TTS engine with appropriate settings"""
        try:
            # Set default properties
            self.engine.setProperty('rate', DEFAULT_SPEECH_RATE)
            self.engine.setProperty('volume', DEFAULT_VOLUME)
            
            # Try to find and set the best available voice
            voices = self.get_available_voices()
            if voices:
                self.engine.setProperty('voice', voices[0]['id'])
                
        except Exception as e:
            print(f"Warning: TTS Engine property setup error: {e}")
    
    def get_available_voices(self) -> List[Dict]:
        """
        Get list of available voices
        
        Returns:
            List[Dict]: List of available voices with their properties
        """
        try:
            voices = self.engine.getProperty('voices')
            if not voices:
                return []
            
            voice_list = []
            for voice in voices:
                voice_info = {
                    'id': voice.id,
                    'name': getattr(voice, 'name', 'Unknown'),
                    'languages': getattr(voice, 'languages', []),
                    'gender': getattr(voice, 'gender', 'Unknown')
                }
                voice_list.append(voice_info)
            
            return voice_list
        except Exception as e:
            print(f"Error getting voices: {e}")
            return []
    
    def set_voice(self, voice_id: str) -> bool:
        """
        Set the voice for TTS
        
        Args:
            voice_id (str): Voice ID to set
            
        Returns:
            bool: True if voice was set successfully
        """
        try:
            self.engine.setProperty('voice', voice_id)
            return True
        except Exception as e:
            print(f"Error setting voice: {e}")
            return False
    
    def set_speech_rate(self, rate: int) -> bool:
        """
        Set speech rate
        
        Args:
            rate (int): Speech rate (words per minute)
            
        Returns:
            bool: True if rate was set successfully
        """
        try:
            self.engine.setProperty('rate', rate)
            return True
        except Exception as e:
            print(f"Error setting speech rate: {e}")
            return False
    
    def set_volume(self, volume: float) -> bool:
        """
        Set volume level
        
        Args:
            volume (float): Volume level (0.0 to 1.0)
            
        Returns:
            bool: True if volume was set successfully
        """
        try:
            # Clamp volume between 0.0 and 1.0
            volume = max(0.0, min(1.0, volume))
            self.engine.setProperty('volume', volume)
            return True
        except Exception as e:
            print(f"Error setting volume: {e}")
            return False
    
    def speak_text(self, text: str, blocking: bool = False) -> bool:
        """
        Speak the given text
        
        Args:
            text (str): Text to speak
            blocking (bool): If True, blocks until speech is complete
            
        Returns:
            bool: True if speech started successfully
        """
        if not text or not text.strip():
            return False
        
        try:
            if blocking:
                self._speak_blocking(text)
            else:
                self._speak_non_blocking(text)
            return True
        except Exception as e:
            print(f"Error during speech synthesis: {e}")
            return False
    
    def _speak_blocking(self, text: str):
        """Speak text in blocking mode"""
        self.is_speaking = True
        try:
            self.engine.say(text)
            self.engine.runAndWait()
        finally:
            self.is_speaking = False
    
    def _speak_non_blocking(self, text: str):
        """Speak text in non-blocking mode"""
        if self.is_speaking:
            self.stop_speaking()
        
        def speak_thread():
            self._speak_blocking(text)
        
        self.speech_thread = threading.Thread(target=speak_thread, daemon=True)
        self.speech_thread.start()
    
    def stop_speaking(self) -> bool:
        """
        Stop current speech synthesis
        
        Returns:
            bool: True if stopped successfully
        """
        try:
            if self.engine and self.is_speaking:
                self.engine.stop()
            self.is_speaking = False
            return True
        except Exception as e:
            print(f"Error stopping speech: {e}")
            return False
    
    def save_to_file(self, text: str, file_path: str) -> bool:
        """
        Save text as audio file
        
        Args:
            text (str): Text to convert to audio
            file_path (str): Path where to save the audio file
            
        Returns:
            bool: True if saved successfully
        """
        if not text or not text.strip():
            return False
        
        try:
            self.engine.save_to_file(text, file_path)
            self.engine.runAndWait()
            return True
        except Exception as e:
            print(f"Error saving audio file: {e}")
            return False
    
    def get_current_properties(self) -> Dict:
        """
        Get current TTS engine properties
        
        Returns:
            Dict: Current engine properties
        """
        try:
            return {
                'rate': self.engine.getProperty('rate'),
                'volume': self.engine.getProperty('volume'),
                'voice': self.engine.getProperty('voice')
            }
        except Exception as e:
            print(f"Error getting properties: {e}")
            return {}
    
    def is_engine_busy(self) -> bool:
        """
        Check if TTS engine is currently speaking
        
        Returns:
            bool: True if engine is busy speaking
        """
        return self.is_speaking
    
    def cleanup(self):
        """Clean up TTS engine resources"""
        try:
            if self.is_speaking:
                self.stop_speaking()
            if self.speech_thread and self.speech_thread.is_alive():
                self.speech_thread.join(timeout=1.0)
        except Exception as e:
            print(f"Error during cleanup: {e}")


# Singleton instance for global access
_tts_instance = None

def get_tts_engine() -> TTSEngine:
    """Get singleton TTS engine instance"""
    global _tts_instance
    if _tts_instance is None:
        _tts_instance = TTSEngine()
    return _tts_instance