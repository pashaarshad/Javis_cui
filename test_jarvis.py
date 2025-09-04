import sys
import os

def test_imports():
    """Test if all required libraries can be imported"""
    print("Testing library imports...")
    
    try:
        import speech_recognition as sr
        print("✓ speech_recognition imported successfully")
    except ImportError as e:
        print(f"✗ speech_recognition import failed: {e}")
        return False
    
    try:
        import pyttsx3
        print("✓ pyttsx3 imported successfully")
    except ImportError as e:
        print(f"✗ pyttsx3 import failed: {e}")
        return False
    
    try:
        import pyaudio
        print("✓ pyaudio imported successfully")
    except ImportError as e:
        print(f"✗ pyaudio import failed: {e}")
        return False
    
    try:
        import wikipedia
        print("✓ wikipedia imported successfully")
    except ImportError as e:
        print(f"✗ wikipedia import failed: {e}")
        return False
    
    try:
        import requests
        print("✓ requests imported successfully")
    except ImportError as e:
        print(f"✗ requests import failed: {e}")
        return False
    
    try:
        import psutil
        print("✓ psutil imported successfully")
    except ImportError as e:
        print(f"✗ psutil import failed: {e}")
        return False
    
    return True

def test_text_to_speech():
    """Test text-to-speech functionality"""
    print("\nTesting text-to-speech...")
    try:
        import pyttsx3
        engine = pyttsx3.init()
        engine.say("JARVIS text to speech test successful")
        engine.runAndWait()
        print("✓ Text-to-speech working correctly")
        return True
    except Exception as e:
        print(f"✗ Text-to-speech test failed: {e}")
        return False

def test_microphone():
    """Test microphone availability"""
    print("\nTesting microphone...")
    try:
        import speech_recognition as sr
        r = sr.Recognizer()
        mic = sr.Microphone()
        print("✓ Microphone detected")
        
        # Test ambient noise adjustment
        with mic as source:
            r.adjust_for_ambient_noise(source, duration=1)
        print("✓ Ambient noise calibration successful")
        return True
    except Exception as e:
        print(f"✗ Microphone test failed: {e}")
        print("Make sure a microphone is connected and accessible")
        return False

def main():
    """Run all tests"""
    print("JARVIS AI Assistant - System Test")
    print("=" * 40)
    
    # Test imports
    if not test_imports():
        print("\n❌ Import test failed. Please check library installations.")
        return False
    
    # Test text-to-speech
    if not test_text_to_speech():
        print("\n❌ Text-to-speech test failed.")
        return False
    
    # Test microphone
    if not test_microphone():
        print("\n❌ Microphone test failed.")
        return False
    
    print("\n" + "=" * 40)
    print("🎉 All tests passed! JARVIS is ready to run.")
    print("\nTo start JARVIS, run: python jarvis.py")
    print("=" * 40)
    
    return True

if __name__ == "__main__":
    main()
