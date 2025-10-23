Sinhala Text-to-Speech System
A comprehensive Sinhala Text-to-Speech (TTS) application with multiple interface options, featuring phonetic conversion and audio generation capabilities.

✨ Features
🗣️ Text-to-Speech: Convert Sinhala text to spoken audio
🔤 Phonetic Conversion: View phonetic representation of Sinhala text
🎛️ Customizable Settings: Adjust speech rate and volume
📁 File Support: Load text files and save audio files
🖥️ Multiple Interfaces: Choose between desktop GUI or web interface
📊 Text Statistics: View character count, word count, and duration estimates

🧑‍💻 Developed By
This project was developed as part of the Natural Language Processing assignment by:

204142V WLA Nishshanka
204047J DMBM Dissanayake
204096G RL Karunaweera

Faculty of Information Technology
University of Moratuwa

🏗️ Project Structure
sinhala-tts/
├── main.py                 # Main entry point with interface selection
├── config.py              # Configuration settings and constants
├── phoneme_mapper.py       # Sinhala to phonetic conversion
├── tts_engine.py          # Text-to-Speech engine wrapper
├── file_operations.py     # File loading/saving operations
├── gui_tkinter.py         # Desktop GUI using Tkinter
├── streamlit_app.py       # Web interface using Streamlit
├── requirements.txt       # Python dependencies
└── README.md             # This file

🚀 Installation

Prerequisites
Python 3.7 or higher
pip package manager

Step 1: Clone or Download
Download all the Python files to a directory on your computer.

Step 2: Install Dependencies
bash
# Install core dependencies
pip install pyttsx3

# Install Streamlit for web interface (optional)
pip install streamlit

# Or install all dependencies at once
pip install -r requirements.txt

Step 3: Font Installation (Recommended)
For better Sinhala text display, install a Sinhala Unicode font:

Noto Sans Sinhala (recommended)
FM-Abhaya
Iskoola Pota

🎮 Usage

Method 1: Interactive Menu
Run the main script and choose your preferred interface:

bash
python main.py
This will show a menu where you can select:

Tkinter GUI (Desktop Application)
Streamlit Web App (Browser-based)
Exit

Method 2: Direct Interface Launch
Desktop GUI (Tkinter)
bash
python main.py --gui tkinter
Web Interface (Streamlit)
bash
python main.py --gui streamlit

Method 3: Run Individual Interfaces
Desktop GUI Only
bash
python gui_tkinter.py
Web App Only
bash
streamlit run streamlit_app.py

🖥️ Interface Comparison
Desktop GUI (Tkinter)
✅ Native desktop application
✅ No internet required after installation
✅ Traditional desktop UI
✅ Better for offline use

Web Interface (Streamlit)
✅ Modern, responsive design
✅ Cross-platform compatibility
✅ Easy to share (can be deployed online)
✅ Better visual feedback and statistics
✅ Download functionality for audio files

📖 How to Use
Basic Workflow
Enter Text: Type or paste Sinhala text in the input area
Convert: Click "Convert to Phonetics" to see phonetic representation
Adjust Settings: Use controls to set speech rate and volume
Listen: Click "Speak" to hear the text
Save: Optionally save the audio as a WAV file

Features Available
Text Input
Manual typing in Sinhala
Load sample text for testing
Upload text files (.txt)
Clear text functionality
TTS Controls
Speech Rate: 50-300 words per minute
Volume: 0.0-1.0 (silent to full volume)
Audio Output
Real-time speech synthesis
Save as WAV audio files
Play audio directly in web interface

🔧 Configuration
Edit config.py to customize:

python
# TTS Settings
DEFAULT_SPEECH_RATE = 150  # Words per minute
DEFAULT_VOLUME = 0.8       # Volume level (0.0-1.0)

# GUI Settings
WINDOW_SIZE = "800x600"    # Desktop window size
SINHALA_FONT = "Noto Sans Sinhala"  # Font for Sinhala text

# Sample Text
SAMPLE_SINHALA_TEXT = "Your custom sample text here"
🧩 Module Details
phoneme_mapper.py
Handles conversion of Sinhala Unicode characters to English phonetic equivalents for TTS processing.

tts_engine.py
Wrapper around pyttsx3 TTS engine with enhanced functionality:

Voice management
Property control (rate, volume)
Audio file generation
Thread-safe operations
file_operations.py
Handles all file I/O operations:

Text file loading with encoding detection
Audio file saving
File validation
Path handling
gui_tkinter.py
Desktop GUI implementation using tkinter:

Scrollable text areas
Real-time controls
File dialogs
Status updates
streamlit_app.py
Modern web interface using Streamlit:

Responsive design
File upload/download
Real-time statistics
Audio playback

🔍 Troubleshooting
Common Issues
"No module named 'pyttsx3'"
bash
pip install pyttsx3
"No module named 'tkinter'" (Linux)
bash
# Ubuntu/Debian
sudo apt-get install python3-tk

# Fedora
sudo dnf install tkinter
TTS Engine Not Working
Check if your system has TTS voices installed
On Windows: Should work out of the box
On Linux: Install espeak or festival
On macOS: Uses built-in voices
Sinhala Text Not Displaying
Install a Sinhala Unicode font
Ensure your system supports Sinhala script
Use a proper text input method for Sinhala
Dependency Check
Run dependency check:

bash
python main.py --check-deps

🤝 Contributing
Fork the repository
Create a feature branch
Make your changes
Test with both interfaces
Submit a pull request
📝 License
This project is open source. Feel free to use, modify, and distribute according to your needs.

🆘 Support
If you encounter issues:

Check the troubleshooting section above
Ensure all dependencies are installed correctly
Verify your Python version (3.7+)
Check if your system supports the required TTS features

🔮 Future Enhancements
Multiple voice support
Audio format options (MP3, OGG)
Batch processing
Cloud TTS integration
Enhanced phonetic mapping
Real-time speech recognition
Mobile app interface
Made with ❤️ for the Sinhala language community

