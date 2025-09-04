# JARVIS AI Assistant

A locally running AI assistant built with Python that can understand voice commands and respond with speech.

## Features

- **Voice Recognition**: Understands spoken commands using Google Speech Recognition
- **Text-to-Speech**: Responds with natural voice synthesis
- **Local Operation**: Works completely offline (except for some web searches)
- **Multiple Capabilities**:
  - Time and date queries
  - Wikipedia searches
  - Basic calculations
  - System information
  - Application launching
  - Weather queries (with API key)
  - General conversation

## Quick Start

1. Run the main script:
   ```
   python jarvis.py
   ```

2. Choose your preferred mode:
   - **Interactive Mode**: Type your commands
   - **Voice Mode**: Speak your commands

## Voice Commands Examples

- "Hello JARVIS" - Greeting
- "What time is it?" - Get current time
- "Tell me about artificial intelligence" - Wikipedia search
- "Calculate 25 plus 17" - Basic math
- "Open notepad" - Launch applications
- "What's the system information?" - System stats
- "Goodbye" - Exit the program

## Available Applications to Open

- notepad
- calculator
- browser/chrome/firefox/edge
- explorer
- cmd
- powershell

## Requirements

All required libraries are already installed in the virtual environment.

## Troubleshooting

### Microphone Issues
- Make sure your microphone is connected and working
- Check Windows microphone permissions
- Try speaking closer to the microphone

### Audio Issues
- Ensure speakers/headphones are connected
- Check Windows audio settings
- Try adjusting the volume in the script

### Recognition Issues
- Speak clearly and at a moderate pace
- Ensure good internet connection for Google Speech Recognition
- Try reducing background noise

## Customization

You can modify the `jarvis.py` file to:
- Add new voice commands
- Change the voice properties (speed, volume)
- Add new functionalities
- Customize wake words

## Technical Details

- **Speech Recognition**: Uses Google's speech recognition API
- **Text-to-Speech**: Uses Windows SAPI (Speech API)
- **Microphone Input**: PyAudio for audio capture
- **Voice Processing**: SpeechRecognition library

The assistant runs entirely on your local machine and only requires internet for:
- Google Speech Recognition (for voice-to-text)
- Wikipedia searches
- Weather API calls (if configured)

Enjoy your personal AI assistant!
