"""
Main Entry Point for Sinhala TTS Application
Allows users to choose between different interfaces
"""

import sys
import argparse
import subprocess
import os


def run_tkinter_app():
    """Run the Tkinter GUI application"""
    try:
        from gui_tkinter import main as tkinter_main
        print("Starting Tkinter GUI...")
        tkinter_main()
    except ImportError as e:
        print(f"Error: Failed to import Tkinter GUI: {e}")
        print("Make sure all required modules are installed.")
        return False
    except Exception as e:
        print(f"Error running Tkinter app: {e}")
        return False
    return True


def run_streamlit_app():
    """Run the Streamlit web application"""
    try:
        # Check if streamlit is available
        import streamlit
        
        # Get the path to the streamlit app
        script_dir = os.path.dirname(os.path.abspath(__file__))
        streamlit_script = os.path.join(script_dir, "streamlit_app.py")
        
        if not os.path.exists(streamlit_script):
            print("Error: streamlit_app.py not found!")
            return False
        
        print("Starting Streamlit web application...")
        print("The app will open in your default web browser.")
        print("Press Ctrl+C to stop the server.")
        
        # Run streamlit
        subprocess.run([sys.executable, "-m", "streamlit", "run", streamlit_script])
        
    except ImportError:
        print("Error: Streamlit is not installed!")
        print("Install it using: pip install streamlit")
        return False
    except Exception as e:
        print(f"Error running Streamlit app: {e}")
        return False
    return True


def show_interface_menu():
    """Show interactive menu for interface selection"""
    print("\n" + "="*50)
    print("   Sinhala Text-to-Speech System")
    print("="*50)
    print("\nChoose an interface:")
    print("1. Tkinter GUI (Desktop Application)")
    print("2. Streamlit Web App (Browser-based)")
    print("3. Exit")
    print("-"*50)
    
    while True:
        try:
            choice = input("\nEnter your choice (1-3): ").strip()
            
            if choice == '1':
                return 'tkinter'
            elif choice == '2':
                return 'streamlit'
            elif choice == '3':
                print("Goodbye!")
                return 'exit'
            else:
                print("Invalid choice! Please enter 1, 2, or 3.")
                
        except KeyboardInterrupt:
            print("\n\nExiting...")
            return 'exit'
        except EOFError:
            print("\n\nExiting...")
            return 'exit'


def check_dependencies():
    """Check if required dependencies are installed"""
    required_packages = {
        'pyttsx3': 'Text-to-Speech engine',
        'tkinter': 'GUI framework (usually built-in with Python)',
    }
    
    optional_packages = {
        'streamlit': 'Web framework for Streamlit interface'
    }
    
    missing_required = []
    missing_optional = []
    
    # Check required packages
    for package, description in required_packages.items():
        try:
            if package == 'tkinter':
                import tkinter
            else:
                __import__(package)
        except ImportError:
            missing_required.append((package, description))
    
    # Check optional packages
    for package, description in optional_packages.items():
        try:
            __import__(package)
        except ImportError:
            missing_optional.append((package, description))
    
    if missing_required:
        print("❌ Missing required packages:")
        for package, description in missing_required:
            print(f"   - {package}: {description}")
        print("\nInstall required packages using:")
        print("pip install pyttsx3")
        return False
    
    if missing_optional:
        print("⚠️  Optional packages not installed:")
        for package, description in missing_optional:
            print(f"   - {package}: {description}")
        print("\nTo use Streamlit interface, install:")
        print("pip install streamlit")
    
    print("✅ Core dependencies satisfied!")
    return True


def main():
    """Main entry point"""
    parser = argparse.ArgumentParser(
        description="Sinhala Text-to-Speech System",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python main.py                    # Show interface selection menu
  python main.py --gui tkinter      # Launch Tkinter GUI directly
  python main.py --gui streamlit    # Launch Streamlit web app directly
  python main.py --check-deps      # Check dependencies only
        """
    )
    
    parser.add_argument(
        '--gui', 
        choices=['tkinter', 'streamlit'],
        help='Choose GUI interface directly'
    )
    
    parser.add_argument(
        '--check-deps',
        action='store_true',
        help='Check dependencies and exit'
    )
    
    args = parser.parse_args()
    
    # Check dependencies first
    if not check_dependencies():
        return 1
    
    if args.check_deps:
        return 0
    
    # Determine interface to use
    interface = args.gui
    
    if not interface:
        interface = show_interface_menu()
    
    if interface == 'exit':
        return 0
    
    # Launch the selected interface
    success = False
    
    if interface == 'tkinter':
        success = run_tkinter_app()
    elif interface == 'streamlit':
        success = run_streamlit_app()
    else:
        print(f"Unknown interface: {interface}")
        return 1
    
    return 0 if success else 1


if __name__ == "__main__":
    exit_code = main()
    sys.exit(exit_code)