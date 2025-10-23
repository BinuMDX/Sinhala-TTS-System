"""
Configuration settings for Sinhala TTS Application
"""

# TTS Engine Settings
DEFAULT_SPEECH_RATE = 150
DEFAULT_VOLUME = 0.8
MIN_SPEECH_RATE = 50
MAX_SPEECH_RATE = 300
MIN_VOLUME = 0.0
MAX_VOLUME = 1.0

# GUI Settings
WINDOW_TITLE = "Sinhala Text-to-Speech System"
WINDOW_SIZE = "800x600"
SINHALA_FONT = "Noto Sans Sinhala"
PHONETIC_FONT = "Consolas"
TITLE_FONT = ("Arial", 16, "bold")
DEFAULT_FONT_SIZE = 12
PHONETIC_FONT_SIZE = 10

# File Settings
SUPPORTED_TEXT_FORMATS = [("Text files", "*.txt"), ("All files", "*.*")]
SUPPORTED_AUDIO_FORMATS = [("WAV files", "*.wav"), ("All files", "*.*")]
DEFAULT_AUDIO_EXTENSION = ".wav"
DEFAULT_ENCODING = "utf-8"

# Sample Text
SAMPLE_SINHALA_TEXT = """සුභ උදෑසනක්! මේ සිංහල පෙළ කථන පද්ධතියයි.
ආයුබෝවන්! ඔබට කෙසේද?
මම සිංහල භාෂාව ඉගෙන ගන්නවා."""

# Streamlit Settings
STREAMLIT_PAGE_TITLE = "Sinhala TTS System"
STREAMLIT_PAGE_ICON = "🗣️"
STREAMLIT_LAYOUT = "wide"