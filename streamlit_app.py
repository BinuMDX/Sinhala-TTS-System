"""
Streamlit Frontend for Sinhala TTS Application
Modern web-based interface using Streamlit
"""

import streamlit as st
import os
import tempfile
from io import BytesIO
import time

from phoneme_mapper import SinhalaPhonemeMapper
from tts_engine import get_tts_engine
from file_operations import FileOperations
from config import *


class SinhalaTTSStreamlit:
    def __init__(self):
        self.phoneme_mapper = SinhalaPhonemeMapper()
        self.tts_engine = get_tts_engine()
        self.file_ops = FileOperations()
        
        # Initialize session state
        self.init_session_state()
    
    def init_session_state(self):
        """Initialize Streamlit session state variables"""
        if 'phonetic_text' not in st.session_state:
            st.session_state.phonetic_text = ""
        if 'sinhala_text' not in st.session_state:
            st.session_state.sinhala_text = ""
        if 'speech_rate' not in st.session_state:
            st.session_state.speech_rate = DEFAULT_SPEECH_RATE
        if 'volume' not in st.session_state:
            st.session_state.volume = DEFAULT_VOLUME
    
    def configure_page(self):
        """Configure Streamlit page settings"""
        st.set_page_config(
            page_title=STREAMLIT_PAGE_TITLE,
            page_icon=STREAMLIT_PAGE_ICON,
            layout=STREAMLIT_LAYOUT,
            initial_sidebar_state="expanded"
        )
    
    def render_header(self):
        """Render application header"""
        st.title("🗣️ Sinhala Text-to-Speech System")
        st.markdown("---")
        
        col1, col2, col3 = st.columns([1, 2, 1])
        with col2:
            st.markdown(
                """
                <div style='text-align: center; color: #666;'>
                    Convert Sinhala text to speech with phonetic representation
                </div>
                """, 
                unsafe_allow_html=True
            )
        st.markdown("---")
    
    def render_sidebar(self):
        """Render sidebar with controls"""
        with st.sidebar:
            st.header("🎛️ TTS Controls")
            
            # Speech rate control
            st.session_state.speech_rate = st.slider(
                "Speech Rate (WPM)",
                min_value=MIN_SPEECH_RATE,
                max_value=MAX_SPEECH_RATE,
                value=st.session_state.speech_rate,
                step=10,
                help="Words per minute"
            )
            
            # Volume control
            st.session_state.volume = st.slider(
                "Volume",
                min_value=MIN_VOLUME,
                max_value=MAX_VOLUME,
                value=st.session_state.volume,
                step=0.1,
                format="%.1f",
                help="Volume level"
            )
            
            st.markdown("---")
            
            # Voice information
            st.subheader("🎤 Voice Info")
            voices = self.tts_engine.get_available_voices()
            if voices:
                current_voice = voices[0]  # Using first available voice
                st.info(f"**Voice:** {current_voice.get('name', 'Default')}")
            else:
                st.warning("No voices available")
            
            st.markdown("---")
            
            # File operations
            st.subheader("📁 File Operations")
            
            # Upload text file
            uploaded_file = st.file_uploader(
                "Upload Text File",
                type=['txt'],
                help="Upload a text file containing Sinhala text"
            )
            
            if uploaded_file is not None:
                try:
                    content = uploaded_file.read().decode('utf-8')
                    st.session_state.sinhala_text = content
                    st.success("✅ File uploaded successfully!")
                except Exception as e:
                    st.error(f"❌ Error reading file: {e}")
            
            # Sample text button
            if st.button("📝 Load Sample Text", use_container_width=True):
                st.session_state.sinhala_text = SAMPLE_SINHALA_TEXT
                st.success("✅ Sample text loaded!")
    
    def render_text_input(self):
        """Render text input section"""
        st.header("📝 Sinhala Text Input")
        
        # Text area for Sinhala input
        sinhala_text = st.text_area(
            "Enter Sinhala text:",
            value=st.session_state.sinhala_text,
            height=200,
            placeholder="ඔබේ සිංහල පෙළ මෙහි ලියන්න...",
            help="Type or paste your Sinhala text here"
        )
        
        # Update session state
        st.session_state.sinhala_text = sinhala_text
        
        # Action buttons
        col1, col2, col3 = st.columns([1, 1, 2])
        
        with col1:
            if st.button("🔄 Convert to Phonetics", use_container_width=True):
                self.convert_to_phonetics()
        
        with col2:
            if st.button("🗑️ Clear Text", use_container_width=True):
                st.session_state.sinhala_text = ""
                st.session_state.phonetic_text = ""
                st.rerun()
    
    def render_phonetic_output(self):
        """Render phonetic output section"""
        st.header("🔤 Phonetic Representation")
        
        # Display phonetic text
        phonetic_text = st.text_area(
            "Phonetic representation:",
            value=st.session_state.phonetic_text,
            height=150,
            disabled=True,
            help="Phonetic representation of the Sinhala text"
        )
        
        # Action buttons
        col1, col2, col3 = st.columns([1, 1, 1])
        
        with col1:
            if st.button("🔊 Speak", use_container_width=True):
                self.speak_text()
        
        with col2:
            if st.button("💾 Save Audio", use_container_width=True):
                self.save_audio()
        
        with col3:
            if st.button("📋 Copy Phonetics", use_container_width=True):
                if st.session_state.phonetic_text:
                    st.code(st.session_state.phonetic_text)
                    st.success("✅ Phonetic text displayed above for copying!")
                else:
                    st.warning("⚠️ No phonetic text to copy!")
    
    def render_statistics(self):
        """Render text statistics"""
        if st.session_state.sinhala_text or st.session_state.phonetic_text:
            st.header("📊 Text Statistics")
            
            col1, col2, col3, col4 = st.columns(4)
            
            with col1:
                char_count = len(st.session_state.sinhala_text)
                st.metric("Characters", char_count)
            
            with col2:
                word_count = len(st.session_state.sinhala_text.split()) if st.session_state.sinhala_text else 0
                st.metric("Words", word_count)
            
            with col3:
                phonetic_chars = len(st.session_state.phonetic_text)
                st.metric("Phonetic Chars", phonetic_chars)
            
            with col4:
                # Estimate speech duration (rough calculation)
                if word_count > 0:
                    duration = (word_count / st.session_state.speech_rate) * 60
                    st.metric("Est. Duration", f"{duration:.1f}s")
                else:
                    st.metric("Est. Duration", "0s")
    
    def convert_to_phonetics(self):
        """Convert Sinhala text to phonetic representation"""
        if not st.session_state.sinhala_text.strip():
            st.error("⚠️ Please enter some Sinhala text first!")
            return
        
        try:
            with st.spinner("Converting to phonetics..."):
                phonetic_text = self.phoneme_mapper.sinhala_to_phonetic(st.session_state.sinhala_text)
                st.session_state.phonetic_text = phonetic_text
            
            st.success("✅ Text converted to phonetics successfully!")
            st.rerun()
            
        except Exception as e:
            st.error(f"❌ Conversion failed: {str(e)}")
    
    def speak_text(self):
        """Speak the phonetic text"""
        # Convert if not already done
        if not st.session_state.phonetic_text and st.session_state.sinhala_text:
            self.convert_to_phonetics()
        
        if not st.session_state.phonetic_text:
            st.error("⚠️ No text to speak! Please enter and convert some text first.")
            return
        
        try:
            # Update TTS settings
            self.tts_engine.set_speech_rate(st.session_state.speech_rate)
            self.tts_engine.set_volume(st.session_state.volume)
            
            # Create a temporary audio file
            with tempfile.NamedTemporaryFile(delete=False, suffix='.wav') as tmp_file:
                tmp_path = tmp_file.name
            
            with st.spinner("Generating speech..."):
                success = self.tts_engine.save_to_file(st.session_state.phonetic_text, tmp_path)
            
            if success and os.path.exists(tmp_path):
                # Play audio in Streamlit
                with open(tmp_path, 'rb') as audio_file:
                    audio_bytes = audio_file.read()
                
                st.audio(audio_bytes, format='audio/wav')
                st.success("🔊 Audio generated successfully!")
                
                # Clean up temporary file
                try:
                    os.unlink(tmp_path)
                except:
                    pass
            else:
                st.error("❌ Failed to generate audio!")
                
        except Exception as e:
            st.error(f"❌ Speech synthesis failed: {str(e)}")
    
    def save_audio(self):
        """Save phonetic text as audio file"""
        if not st.session_state.phonetic_text:
            st.error("⚠️ No phonetic text to save! Please convert some text first.")
            return
        
        try:
            # Update TTS settings
            self.tts_engine.set_speech_rate(st.session_state.speech_rate)
            self.tts_engine.set_volume(st.session_state.volume)
            
            # Create audio in memory
            with tempfile.NamedTemporaryFile(delete=False, suffix='.wav') as tmp_file:
                tmp_path = tmp_file.name
            
            with st.spinner("Generating audio file..."):
                success = self.tts_engine.save_to_file(st.session_state.phonetic_text, tmp_path)
            
            if success and os.path.exists(tmp_path):
                # Read the file and offer download
                with open(tmp_path, 'rb') as audio_file:
                    audio_data = audio_file.read()
                
                # Generate filename
                timestamp = int(time.time())
                filename = f"sinhala_tts_{timestamp}.wav"
                
                st.download_button(
                    label="📥 Download Audio File",
                    data=audio_data,
                    file_name=filename,
                    mime="audio/wav",
                    use_container_width=True
                )
                
                st.success("✅ Audio file ready for download!")
                
                # Clean up
                try:
                    os.unlink(tmp_path)
                except:
                    pass
            else:
                st.error("❌ Failed to generate audio file!")
                
        except Exception as e:
            st.error(f"❌ Failed to save audio: {str(e)}")
    
    def render_help(self):
        """Render help and information"""
        with st.expander("ℹ️ Help & Information"):
            st.markdown("""
            ### How to use this application:
            
            1. **Enter Text**: Type or paste Sinhala text in the input area
            2. **Convert**: Click "Convert to Phonetics" to see the phonetic representation
            3. **Listen**: Click "Speak" to hear the text spoken aloud
            4. **Save**: Click "Save Audio" to download the audio as a WAV file
            
            ### Features:
            - 🎛️ Adjustable speech rate and volume
            - 📁 File upload support for text files
            - 📝 Sample text for testing
            - 📊 Text statistics
            - 💾 Audio download functionality
            
            ### Tips:
            - Use the sidebar controls to adjust speech settings
            - The phonetic representation shows how the text will be pronounced
            - You can upload `.txt` files containing Sinhala text
            - Audio files are generated in WAV format for best quality
            """)
    
    def run(self):
        """Run the Streamlit application"""
        self.configure_page()
        self.render_header()
        self.render_sidebar()
        
        # Main content area
        self.render_text_input()
        st.markdown("---")
        self.render_phonetic_output()
        st.markdown("---")
        self.render_statistics()
        st.markdown("---")
        self.render_help()
        
        # Footer
        st.markdown("---")
        st.markdown(
            """
            <div style='text-align: center; color: #666; font-size: 0.8em;'>
                Sinhala Text-to-Speech System | Built with Streamlit
            </div>
            """, 
            unsafe_allow_html=True
        )


def main():
    """Main entry point for Streamlit app"""
    app = SinhalaTTSStreamlit()
    app.run()


if __name__ == "__main__":
    main()