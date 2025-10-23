"""
Tkinter GUI Module for Sinhala TTS Application
Provides the original desktop interface using tkinter
"""

import tkinter as tk
from tkinter import ttk, scrolledtext, messagebox, filedialog
import threading
import os
from datetime import datetime

from phoneme_mapper import SinhalaPhonemeMapper
from tts_engine import get_tts_engine
from file_operations import FileOperations
from config import *


class SinhalaTTSGUI:
    def __init__(self, root):
        self.root = root
        self.root.title(WINDOW_TITLE)
        self.root.geometry(WINDOW_SIZE)
        
        # Initialize components
        self.phoneme_mapper = SinhalaPhonemeMapper()
        self.tts_engine = get_tts_engine()
        self.file_ops = FileOperations()
        
        # Create GUI
        self.create_widgets()
        self.configure_styles()
        
        # Bind cleanup
        self.root.protocol("WM_DELETE_WINDOW", self.on_closing)
    
    def create_widgets(self):
        """Create all GUI widgets"""
        # Main frame
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Configure grid weights
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=1)
        
        # Title
        title_label = ttk.Label(main_frame, text=WINDOW_TITLE, font=TITLE_FONT)
        title_label.grid(row=0, column=0, columnspan=3, pady=(0, 20))
        
        # Input section
        self.create_input_section(main_frame)
        
        # Phonetic output section
        self.create_phonetic_section(main_frame)
        
        # Controls section
        self.create_controls_section(main_frame)
        
        # Action buttons
        self.create_button_section(main_frame)
        
        # Status bar
        self.create_status_bar(main_frame)
        
        # Configure grid weights for resizing
        main_frame.rowconfigure(1, weight=1)
        main_frame.rowconfigure(2, weight=1)
    
    def create_input_section(self, parent):
        """Create text input section"""
        input_frame = ttk.LabelFrame(parent, text="Sinhala Text Input", padding="10")
        input_frame.grid(row=1, column=0, columnspan=3, sticky=(tk.W, tk.E, tk.N, tk.S), pady=(0, 10))
        input_frame.columnconfigure(0, weight=1)
        
        # Text input area
        self.text_input = scrolledtext.ScrolledText(
            input_frame, height=8, width=60, 
            font=(SINHALA_FONT, DEFAULT_FONT_SIZE)
        )
        self.text_input.grid(row=0, column=0, columnspan=2, sticky=(tk.W, tk.E, tk.N, tk.S), pady=(0, 10))
        
        # Sample text button
        sample_btn = ttk.Button(input_frame, text="Load Sample Text", command=self.load_sample_text)
        sample_btn.grid(row=1, column=0, sticky=tk.W)
        
        # Clear button
        clear_btn = ttk.Button(input_frame, text="Clear Text", command=self.clear_text)
        clear_btn.grid(row=1, column=1, sticky=tk.E)
        
        input_frame.rowconfigure(0, weight=1)
    
    def create_phonetic_section(self, parent):
        """Create phonetic output section"""
        phonetic_frame = ttk.LabelFrame(parent, text="Phonetic Representation", padding="10")
        phonetic_frame.grid(row=2, column=0, columnspan=3, sticky=(tk.W, tk.E, tk.N, tk.S), pady=(0, 10))
        phonetic_frame.columnconfigure(0, weight=1)
        
        self.phonetic_output = scrolledtext.ScrolledText(
            phonetic_frame, height=6, width=60, 
            font=(PHONETIC_FONT, PHONETIC_FONT_SIZE), state='disabled'
        )
        self.phonetic_output.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        phonetic_frame.rowconfigure(0, weight=1)
    
    def create_controls_section(self, parent):
        """Create TTS controls section"""
        controls_frame = ttk.LabelFrame(parent, text="TTS Controls", padding="10")
        controls_frame.grid(row=3, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=(0, 10))
        
        # Speed control
        ttk.Label(controls_frame, text="Speed:").grid(row=0, column=0, sticky=tk.W)
        self.speed_var = tk.IntVar(value=DEFAULT_SPEECH_RATE)
        speed_scale = ttk.Scale(
            controls_frame, from_=MIN_SPEECH_RATE, to=MAX_SPEECH_RATE, 
            variable=self.speed_var, orient=tk.HORIZONTAL, length=200
        )
        speed_scale.grid(row=0, column=1, sticky=(tk.W, tk.E), padx=(5, 0))
        self.speed_label = ttk.Label(controls_frame, text=str(DEFAULT_SPEECH_RATE))
        self.speed_label.grid(row=0, column=2, sticky=tk.W, padx=(5, 0))
        speed_scale.configure(command=self.update_speed_label)
        
        # Volume control
        ttk.Label(controls_frame, text="Volume:").grid(row=1, column=0, sticky=tk.W)
        self.volume_var = tk.DoubleVar(value=DEFAULT_VOLUME)
        volume_scale = ttk.Scale(
            controls_frame, from_=MIN_VOLUME, to=MAX_VOLUME, 
            variable=self.volume_var, orient=tk.HORIZONTAL, length=200
        )
        volume_scale.grid(row=1, column=1, sticky=(tk.W, tk.E), padx=(5, 0))
        self.volume_label = ttk.Label(controls_frame, text=str(DEFAULT_VOLUME))
        self.volume_label.grid(row=1, column=2, sticky=tk.W, padx=(5, 0))
        volume_scale.configure(command=self.update_volume_label)
        
        controls_frame.columnconfigure(1, weight=1)
    
    def create_button_section(self, parent):
        """Create action buttons section"""
        button_frame = ttk.Frame(parent)
        button_frame.grid(row=4, column=0, columnspan=3, pady=(10, 0))
        
        # Convert to phonetics button
        convert_btn = ttk.Button(button_frame, text="Convert to Phonetics", command=self.convert_to_phonetics)
        convert_btn.grid(row=0, column=0, padx=(0, 10))
        
        # Speak button
        self.speak_btn = ttk.Button(button_frame, text="Speak", command=self.speak_text)
        self.speak_btn.grid(row=0, column=1, padx=(0, 10))
        
        # Stop button
        self.stop_btn = ttk.Button(button_frame, text="Stop", command=self.stop_speaking, state='disabled')
        self.stop_btn.grid(row=0, column=2, padx=(0, 10))
        
        # Save audio button
        save_btn = ttk.Button(button_frame, text="Save as Audio", command=self.save_audio)
        save_btn.grid(row=0, column=3, padx=(0, 10))
        
        # Load file button
        load_btn = ttk.Button(button_frame, text="Load Text File", command=self.load_text_file)
        load_btn.grid(row=0, column=4)
    
    def create_status_bar(self, parent):
        """Create status bar"""
        self.status_var = tk.StringVar(value="Ready")
        status_bar = ttk.Label(parent, textvariable=self.status_var, relief=tk.SUNKEN, anchor=tk.W)
        status_bar.grid(row=5, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=(10, 0))
    
    def configure_styles(self):
        """Configure GUI styles"""
        style = ttk.Style()
        style.theme_use('clam')
    
    def update_speed_label(self, value):
        """Update speed label"""
        self.speed_label.config(text=str(int(float(value))))
    
    def update_volume_label(self, value):
        """Update volume label"""
        self.volume_label.config(text=f"{float(value):.1f}")
    
    def load_sample_text(self):
        """Load sample Sinhala text"""
        self.text_input.delete(1.0, tk.END)
        self.text_input.insert(1.0, SAMPLE_SINHALA_TEXT)
        self.status_var.set("Sample text loaded")
    
    def clear_text(self):
        """Clear all text areas"""
        self.text_input.delete(1.0, tk.END)
        self.phonetic_output.config(state='normal')
        self.phonetic_output.delete(1.0, tk.END)
        self.phonetic_output.config(state='disabled')
        self.status_var.set("Text cleared")
    
    def convert_to_phonetics(self):
        """Convert input text to phonetic representation"""
        sinhala_text = self.text_input.get(1.0, tk.END).strip()
        
        if not sinhala_text:
            messagebox.showwarning("Warning", "Please enter some Sinhala text first!")
            return
        
        try:
            phonetic_text = self.phoneme_mapper.sinhala_to_phonetic(sinhala_text)
            
            self.phonetic_output.config(state='normal')
            self.phonetic_output.delete(1.0, tk.END)
            self.phonetic_output.insert(1.0, phonetic_text)
            self.phonetic_output.config(state='disabled')
            
            self.status_var.set("Text converted to phonetics")
        except Exception as e:
            messagebox.showerror("Error", f"Conversion failed: {str(e)}")
    
    def speak_text(self):
        """Speak the phonetic text"""
        phonetic_text = self.phonetic_output.get(1.0, tk.END).strip()
        
        if not phonetic_text:
            # Convert first if not done
            self.convert_to_phonetics()
            phonetic_text = self.phonetic_output.get(1.0, tk.END).strip()
        
        if not phonetic_text:
            messagebox.showwarning("Warning", "No text to speak!")
            return
        
        # Update TTS engine properties
        self.tts_engine.set_speech_rate(self.speed_var.get())
        self.tts_engine.set_volume(self.volume_var.get())
        
        # Start speaking in a separate thread
        def speak_thread():
            try:
                self.speak_btn.config(state='disabled')
                self.stop_btn.config(state='normal')
                self.status_var.set("Speaking...")
                
                self.tts_engine.speak_text(phonetic_text, blocking=True)
                
            except Exception as e:
                messagebox.showerror("Error", f"Speech synthesis failed: {str(e)}")
            finally:
                self.speak_btn.config(state='normal')
                self.stop_btn.config(state='disabled')
                self.status_var.set("Ready")
        
        threading.Thread(target=speak_thread, daemon=True).start()
    
    def stop_speaking(self):
        """Stop current speech synthesis"""
        try:
            self.tts_engine.stop_speaking()
            self.speak_btn.config(state='normal')
            self.stop_btn.config(state='disabled')
            self.status_var.set("Speech stopped")
        except Exception as e:
            messagebox.showerror("Error", f"Failed to stop speech: {str(e)}")
    
    def save_audio(self):
        """Save phonetic text as audio file"""
        phonetic_text = self.phonetic_output.get(1.0, tk.END).strip()
        
        if not phonetic_text:
            messagebox.showwarning("Warning", "No phonetic text to save!")
            return
        
        # Get save location
        file_path = filedialog.asksaveasfilename(
            defaultextension=DEFAULT_AUDIO_EXTENSION,
            filetypes=SUPPORTED_AUDIO_FORMATS,
            title="Save Audio File"
        )
        
        if file_path:
            try:
                # Update TTS engine properties
                self.tts_engine.set_speech_rate(self.speed_var.get())
                self.tts_engine.set_volume(self.volume_var.get())
                
                # Save to file
                success = self.tts_engine.save_to_file(phonetic_text, file_path)
                
                if success:
                    self.status_var.set(f"Audio saved to: {file_path}")
                    messagebox.showinfo("Success", f"Audio saved successfully to:\n{file_path}")
                else:
                    messagebox.showerror("Error", "Failed to save audio file")
                
            except Exception as e:
                messagebox.showerror("Error", f"Failed to save audio: {str(e)}")
    
    def load_text_file(self):
        """Load text from file"""
        file_path = filedialog.askopenfilename(
            filetypes=SUPPORTED_TEXT_FORMATS,
            title="Load Text File"
        )
        
        if file_path:
            success, content, error = self.file_ops.load_text_file(file_path)
            
            if success:
                self.text_input.delete(1.0, tk.END)
                self.text_input.insert(1.0, content)
                self.status_var.set(f"Text loaded from: {os.path.basename(file_path)}")
            else:
                messagebox.showerror("Error", f"Failed to load file: {error}")
    
    def on_closing(self):
        """Handle application closing"""
        try:
            self.tts_engine.cleanup()
        finally:
            self.root.destroy()


def main():
    """Main application entry point"""
    root = tk.Tk()
    app = SinhalaTTSGUI(root)
    
    # Center window on screen
    root.update_idletasks()
    x = (root.winfo_screenwidth() // 2) - (root.winfo_width() // 2)
    y = (root.winfo_screenheight() // 2) - (root.winfo_height() // 2)
    root.geometry(f"+{x}+{y}")
    
    root.mainloop()


if __name__ == "__main__":
    main()