"""
Test script to verify all imports work correctly
"""

def test_imports():
    """Test all module imports"""
    print("Testing imports...")
    
    try:
        print("✓ Testing config...")
        import config
        print(f"  - DEFAULT_SPEECH_RATE: {config.DEFAULT_SPEECH_RATE}")
        print(f"  - SAMPLE_SINHALA_TEXT: {config.SAMPLE_SINHALA_TEXT[:30]}...")
        
        print("✓ Testing phoneme_mapper...")
        from phoneme_mapper import SinhalaPhonemeMapper
        mapper = SinhalaPhonemeMapper()
        print(f"  - Created mapper with {len(mapper.get_all_mappings())} mappings")
        
        print("✓ Testing tts_engine...")
        from tts_engine import get_tts_engine
        engine = get_tts_engine()
        print(f"  - TTS engine initialized: {engine is not None}")
        
        print("✓ Testing file_operations...")
        from file_operations import FileOperations
        file_ops = FileOperations()
        print("  - FileOperations class imported successfully")
        
        print("✓ Testing tkinter imports...")
        import tkinter as tk
        from tkinter import ttk
        print("  - tkinter available")
        
        try:
            print("✓ Testing streamlit...")
            import streamlit as st
            print("  - streamlit available")
        except ImportError:
            print("⚠ streamlit not available (install with: pip install streamlit)")
        
        print("\n🎉 All core imports successful!")
        return True
        
    except Exception as e:
        print(f"❌ Import error: {e}")
        import traceback
        traceback.print_exc()
        return False

def test_basic_functionality():
    """Test basic functionality"""
    print("\nTesting basic functionality...")
    
    try:
        from phoneme_mapper import SinhalaPhonemeMapper
        mapper = SinhalaPhonemeMapper()
        
        test_text = "සුභ උදෑසනක්"
        phonetic = mapper.sinhala_to_phonetic(test_text)
        print(f"✓ Phonetic conversion: '{test_text}' -> '{phonetic}'")
        
        from tts_engine import get_tts_engine
        engine = get_tts_engine()
        voices = engine.get_available_voices()
        print(f"✓ Available voices: {len(voices)}")
        
        print("🎉 Basic functionality test passed!")
        return True
        
    except Exception as e:
        print(f"❌ Functionality test error: {e}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    print("="*50)
    print("  Sinhala TTS Import Test")
    print("="*50)
    
    imports_ok = test_imports()
    
    if imports_ok:
        functionality_ok = test_basic_functionality()
        
        if functionality_ok:
            print("\n✅ All tests passed! You can now run the main application.")
        else:
            print("\n❌ Functionality tests failed.")
    else:
        print("\n❌ Import tests failed. Please check your installation.")
    
    print("\nTo run the main application:")
    print("  python main.py")