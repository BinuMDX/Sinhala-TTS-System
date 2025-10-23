"""
Sinhala to Phonetic Conversion Module
Handles mapping Sinhala characters to English phonetic representations
"""

class SinhalaPhonemeMapper:
    def __init__(self):
        self.phoneme_mappings = self._load_phoneme_mappings()
    
    def _load_phoneme_mappings(self):
        """Load Sinhala character to phoneme mappings"""
        mappings = {
            # Vowels
            'අ': 'a', 'ආ': 'ā', 'ඇ': 'ae', 'ඈ': 'aae', 
            'ඉ': 'i', 'ඊ': 'ii', 'උ': 'u', 'ඌ': 'uu',
            'ඍ': 'ri', 'ඎ': 'rii', 'ඏ': 'lu', 'ඐ': 'luu',
            'එ': 'e', 'ඒ': 'ee', 'ඓ': 'ai', 'ඔ': 'o',
            'ඕ': 'oo', 'ඖ': 'au',
            
            # Consonants
            'ක': 'ka', 'ඛ': 'kha', 'ග': 'ga', 'ඝ': 'gha', 'ඞ': 'nga',
            'ච': 'cha', 'ඡ': 'chha', 'ජ': 'ja', 'ඣ': 'jha', 'ඤ': 'nya',
            'ට': 'ta', 'ඨ': 'tha', 'ඩ': 'da', 'ඪ': 'dha', 'ණ': 'na',
            'ත': 'tha', 'ථ': 'thha', 'ද': 'da', 'ධ': 'dha', 'න': 'na',
            'ප': 'pa', 'ඵ': 'pha', 'බ': 'ba', 'භ': 'bha', 'ම': 'ma',
            'ය': 'ya', 'ර': 'ra', 'ල': 'la', 'ව': 'wa',
            'ශ': 'sha', 'ෂ': 'sha', 'ස': 'sa', 'හ': 'ha',
            'ළ': 'la', 'ෆ': 'fa',
            
            # Diacritics (vowel signs)
            'ා': 'aa', 'ැ': 'ae', 'ෑ': 'aae', 'ි': 'i', 'ී': 'ii',
            'ු': 'u', 'ූ': 'uu', 'ෘ': 'ri', 'ෲ': 'rii',
            'ෟ': 'lu', 'ෳ': 'luu', 'ේ': 'ee', 'ෛ': 'ai',
            'ො': 'o', 'ෝ': 'oo', 'ෞ': 'au',
            
            # Special characters
            '්': '', 'ං': 'ng', 'ඃ': 'h',
            ' ': ' ', '.': '.', ',': ',', '!': '!', '?': '?',
            '\n': '\n', '\t': '\t'
        }
        return mappings
    
    def sinhala_to_phonetic(self, sinhala_text):
        """
        Convert Sinhala text to phonetic representation
        
        Args:
            sinhala_text (str): Input Sinhala text
            
        Returns:
            str: Phonetic representation of the text
        """
        if not sinhala_text:
            return ""
            
        phonetic_text = ""
        i = 0
        
        while i < len(sinhala_text):
            char = sinhala_text[i]
            
            # Handle two-character combinations first
            if i < len(sinhala_text) - 1:
                two_char = char + sinhala_text[i + 1]
                if two_char in self.phoneme_mappings:
                    phonetic_text += self.phoneme_mappings[two_char]
                    i += 2
                    continue
            
            # Handle single characters
            if char in self.phoneme_mappings:
                phonetic_text += self.phoneme_mappings[char]
            else:
                # If character not found, keep it as is
                phonetic_text += char
            
            i += 1
        
        return phonetic_text
    
    def add_phoneme_mapping(self, sinhala_char, phonetic_equivalent):
        """
        Add a new phoneme mapping
        
        Args:
            sinhala_char (str): Sinhala character
            phonetic_equivalent (str): Phonetic equivalent
        """
        self.phoneme_mappings[sinhala_char] = phonetic_equivalent
    
    def get_all_mappings(self):
        """Get all phoneme mappings"""
        return self.phoneme_mappings.copy()
    
    def validate_sinhala_text(self, text):
        """
        Validate if text contains Sinhala characters
        
        Args:
            text (str): Text to validate
            
        Returns:
            bool: True if text contains Sinhala characters
        """
        if not text:
            return False
            
        # Check if text contains Sinhala Unicode range characters
        sinhala_range = range(0x0D80, 0x0DFF + 1)  # Sinhala Unicode block
        return any(ord(char) in sinhala_range for char in text)