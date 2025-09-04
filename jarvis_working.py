import speech_recognition as sr
import datetime
import wikipedia
import webbrowser
import os
import sys
import requests
import json
import subprocess
import time
import threading
from typing import Optional, Dict, Any

class JarvisAI:
    def __init__(self):
        """Initialize JARVIS AI Assistant"""
        self.recognizer = sr.Recognizer()
        self.tts_available = False
        self.microphone_available = False
        
        # Try to initialize text-to-speech
        try:
            import pyttsx3
            self.engine = pyttsx3.init()
            self.setup_voice()
            self.tts_available = True
            print("✓ Text-to-speech initialized successfully")
        except Exception as e:
            print(f"Warning: Text-to-speech not available: {e}")
            print("JARVIS will work in text-only mode.")
        
        self.is_listening = False
        self.wake_words = ["jarvis", "hey jarvis", "hello jarvis"]
        
        # Try to initialize microphone
        try:
            self.microphone = sr.Microphone()
            # Calibrate microphone for ambient noise
            print("Calibrating microphone for ambient noise...")
            with self.microphone as source:
                self.recognizer.adjust_for_ambient_noise(source, duration=1)
            print("✓ Microphone calibrated!")
            self.microphone_available = True
        except Exception as e:
            print(f"Warning: Microphone not available: {e}")
            print("Voice recognition will not be available.")
        
    def setup_voice(self):
        """Setup text-to-speech voice properties"""
        try:
            voices = self.engine.getProperty('voices')
            # Try to set a male voice (usually index 0 or 1)
            if len(voices) > 1:
                self.engine.setProperty('voice', voices[0].id)  # Usually male voice
            
            # Set speech rate and volume
            self.engine.setProperty('rate', 180)  # Speed of speech
            self.engine.setProperty('volume', 0.9)  # Volume level (0.0 to 1.0)
        except Exception as e:
            print(f"Warning: Text-to-speech setup failed: {e}")
    
    def speak(self, text: str):
        """Convert text to speech"""
        print(f"JARVIS: {text}")
        if self.tts_available:
            try:
                self.engine.say(text)
                self.engine.runAndWait()
            except Exception as e:
                print(f"Warning: Speech synthesis failed: {e}")
    
    def listen(self) -> Optional[str]:
        """Listen for audio input and convert to text"""
        if not self.microphone_available:
            return None
            
        try:
            with self.microphone as source:
                print("Listening...")
                # Listen for audio with timeout
                audio = self.recognizer.listen(source, timeout=2, phrase_time_limit=5)
            
            print("Processing speech...")
            # Use Google Speech Recognition
            command = self.recognizer.recognize_google(audio).lower()
            print(f"You said: {command}")
            return command
            
        except sr.UnknownValueError:
            print("Could not understand audio")
            return None
        except sr.RequestError as e:
            print(f"Could not request results; {e}")
            return None
        except sr.WaitTimeoutError:
            return None
        except Exception as e:
            print(f"Listening error: {e}")
            return None
    
    def get_current_time(self) -> str:
        """Get current time"""
        now = datetime.datetime.now()
        return now.strftime("It's %I:%M %p on %A, %B %d, %Y")
    
    def search_wikipedia(self, query: str) -> str:
        """Search Wikipedia for information"""
        try:
            # Get summary from Wikipedia
            result = wikipedia.summary(query, sentences=2)
            return result
        except wikipedia.exceptions.DisambiguationError as e:
            # If there are multiple options, pick the first one
            try:
                result = wikipedia.summary(e.options[0], sentences=2)
                return result
            except:
                return f"Multiple results found for {query}. Please be more specific."
        except wikipedia.exceptions.PageError:
            return f"Sorry, I couldn't find any information about {query} on Wikipedia."
        except Exception as e:
            return f"An error occurred while searching: {str(e)}"
    
    def get_weather(self, city: str = "London") -> str:
        """Get weather information (using a free API)"""
        try:
            # Using a free weather API
            # For demo purposes, return a mock response
            return f"I would need a weather API key to get real weather data for {city}. You can get one from openweathermap.org and add it to the code!"
            
        except Exception as e:
            return f"Sorry, I couldn't get the weather information. Error: {str(e)}"
    
    def open_application(self, app_name: str):
        """Open applications"""
        app_name = app_name.lower()
        
        applications = {
            "notepad": "notepad.exe",
            "calculator": "calc.exe",
            "browser": "start chrome",
            "chrome": "start chrome",
            "firefox": "start firefox",
            "edge": "start msedge",
            "explorer": "explorer.exe",
            "cmd": "cmd.exe",
            "powershell": "powershell.exe"
        }
        
        if app_name in applications:
            try:
                if app_name in ["browser", "chrome", "firefox", "edge"]:
                    os.system(applications[app_name])
                else:
                    subprocess.Popen(applications[app_name])
                return f"Opening {app_name}"
            except Exception as e:
                return f"Sorry, I couldn't open {app_name}. Error: {str(e)}"
        else:
            return f"I don't know how to open {app_name}. Available apps: {', '.join(applications.keys())}"
    
    def get_system_info(self) -> str:
        """Get basic system information"""
        try:
            import platform
            system_info = f"""System Information:
            Operating System: {platform.system()} {platform.version()}
            Computer Name: {platform.node()}
            Processor: {platform.processor()}
            Python Version: {platform.python_version()}"""
            
            return system_info
        except Exception as e:
            return f"Sorry, I couldn't get system information. Error: {str(e)}"
    
    def calculate(self, expression: str) -> str:
        """Perform basic calculations"""
        try:
            # Remove common words and keep only the mathematical expression
            expression = expression.replace("what is", "").replace("calculate", "").strip()
            
            # Basic security: only allow certain characters
            allowed_chars = "0123456789+-*/.() "
            if all(c in allowed_chars for c in expression):
                result = eval(expression)
                return f"The result is {result}"
            else:
                return "Sorry, I can only perform basic mathematical calculations with numbers and operators."
        except Exception as e:
            return f"Sorry, I couldn't calculate that. Error: {str(e)}"
    
    def tell_joke(self) -> str:
        """Tell a random joke"""
        jokes = [
            "Why don't scientists trust atoms? Because they make up everything!",
            "Why did the computer go to the doctor? Because it had a virus!",
            "Why don't programmers like nature? It has too many bugs!",
            "What do you call a computer superhero? A screensaver!",
            "Why did the robot go on a diet? He had a byte problem!"
        ]
        import random
        return random.choice(jokes)
    
    def process_command(self, command: str) -> str:
        """Process voice commands and return appropriate responses"""
        command = command.lower().strip()
        
        # Greeting commands
        if any(word in command for word in ["hello", "hi", "hey"]):
            return "Hello! I'm JARVIS, your AI assistant. How can I help you today?"
        
        # Time commands
        elif any(word in command for word in ["time", "date", "what time"]):
            return self.get_current_time()
        
        # Wikipedia search
        elif any(word in command for word in ["wikipedia", "search", "tell me about", "what is"]) and "calculate" not in command:
            # Extract the search query
            query = command
            for word in ["wikipedia", "search for", "tell me about", "what is", "who is"]:
                query = query.replace(word, "").strip()
            
            if query:
                return self.search_wikipedia(query)
            else:
                return "What would you like me to search for?"
        
        # Weather commands
        elif "weather" in command:
            city = "London"  # Default city
            if " in " in command:
                city = command.split(" in ")[-1].strip()
            return self.get_weather(city)
        
        # Open applications
        elif "open" in command:
            app_name = command.replace("open", "").strip()
            return self.open_application(app_name)
        
        # System information
        elif any(word in command for word in ["system", "computer", "platform"]):
            return self.get_system_info()
        
        # Calculations
        elif any(word in command for word in ["calculate", "what is", "plus", "minus", "multiply", "divide"]) and any(char.isdigit() for char in command):
            return self.calculate(command)
        
        # Jokes
        elif any(word in command for word in ["joke", "funny", "laugh"]):
            return self.tell_joke()
        
        # Exit commands
        elif any(word in command for word in ["goodbye", "bye", "exit", "quit", "stop"]):
            return "Goodbye! Have a great day!"
        
        # Help command
        elif "help" in command:
            return """Here's what I can do:
            - Tell you the time and date
            - Search Wikipedia for information
            - Get weather information (with API key)
            - Open applications (notepad, calculator, browser, etc.)
            - Show system information
            - Perform basic calculations
            - Tell jokes
            - Answer general questions
            
            Just type naturally and I'll try to help!"""
        
        # Default response for unrecognized commands
        else:
            return "I'm not sure how to help with that. Try saying 'help' to see what I can do, or ask me to search for information on Wikipedia."
    
    def start_listening_mode(self):
        """Start continuous listening mode"""
        if not self.microphone_available:
            self.speak("Sorry, microphone is not available. Please use text mode instead.")
            return
            
        self.speak("JARVIS is now active. Say 'JARVIS' followed by your command, or say 'goodbye' to exit.")
        
        while True:
            try:
                command = self.listen()
                
                if command:
                    # Check for wake word or direct command
                    if any(wake_word in command for wake_word in self.wake_words) or self.is_listening:
                        # Remove wake word if present
                        for wake_word in self.wake_words:
                            command = command.replace(wake_word, "").strip()
                        
                        if command:  # If there's a command after the wake word
                            response = self.process_command(command)
                            self.speak(response)
                            
                            # Check for exit commands
                            if any(word in command for word in ["goodbye", "bye", "exit", "quit", "stop"]):
                                break
                        else:
                            self.speak("Yes, I'm listening. How can I help you?")
                
                # Small delay to prevent excessive CPU usage
                time.sleep(0.1)
                
            except KeyboardInterrupt:
                self.speak("JARVIS is shutting down. Goodbye!")
                break
            except Exception as e:
                print(f"Error in listening mode: {e}")
                continue
    
    def run_interactive_mode(self):
        """Run JARVIS in interactive text mode"""
        self.speak("Hello! I'm JARVIS, your AI assistant. You can either use voice commands or type your requests.")
        print("\n" + "="*60)
        print("🤖 JARVIS AI Assistant - Interactive Mode 🤖")
        print("="*60)
        print("Available Features:")
        print("• Wikipedia searches")
        print("• Time and date queries")
        print("• Basic calculations")
        print("• Opening applications")
        print("• System information")
        print("• Telling jokes")
        print("• Weather information (with API key)")
        if self.microphone_available:
            print("• Voice recognition")
        if self.tts_available:
            print("• Text-to-speech")
        print("-" * 60)
        print("Commands:")
        if self.microphone_available:
            print("1. Type 'voice' to switch to voice mode")
        else:
            print("1. Voice mode not available (microphone issue)")
        print("2. Type 'quit' to exit")
        print("3. Type any question or command")
        print("4. Type 'help' for more information")
        print("="*60 + "\n")
        
        # Show some example commands
        print("Example commands:")
        print("• 'What time is it?'")
        print("• 'Tell me about artificial intelligence'")
        print("• 'Calculate 25 plus 17'")
        print("• 'Open calculator'")
        print("• 'Tell me a joke'")
        print("• 'What is the system information?'")
        print("-" * 60)
        
        while True:
            try:
                user_input = input("\n🎤 You: ").strip()
                
                if user_input.lower() in ['quit', 'exit', 'bye']:
                    self.speak("Goodbye! Have a great day!")
                    break
                elif user_input.lower() == 'voice' and self.microphone_available:
                    self.start_listening_mode()
                    break
                elif user_input.lower() == 'voice' and not self.microphone_available:
                    self.speak("Sorry, voice mode is not available due to microphone issues.")
                elif user_input:
                    response = self.process_command(user_input)
                    self.speak(response)
                
            except KeyboardInterrupt:
                self.speak("JARVIS is shutting down. Goodbye!")
                break
            except Exception as e:
                print(f"Error: {e}")

def main():
    """Main function to start JARVIS"""
    print("🚀 Initializing JARVIS AI Assistant...")
    print("=" * 50)
    
    try:
        jarvis = JarvisAI()
        
        print("\n✅ JARVIS is ready!")
        print("Features available:")
        print(f"• Text-to-Speech: {'✅ Yes' if jarvis.tts_available else '❌ No'}")
        print(f"• Voice Recognition: {'✅ Yes' if jarvis.microphone_available else '❌ No'}")
        print("• Wikipedia Search: ✅ Yes")
        print("• Application Control: ✅ Yes")
        print("• System Information: ✅ Yes")
        print("• Calculations: ✅ Yes")
        
        print("\nChoose mode:")
        print("1. Interactive mode (type commands)")
        if jarvis.microphone_available:
            print("2. Voice mode (speak commands)")
        else:
            print("2. Voice mode (not available - microphone issues)")
        
        while True:
            try:
                choice = input("\nEnter your choice (1 or 2): ").strip()
                
                if choice == "1":
                    jarvis.run_interactive_mode()
                    break
                elif choice == "2" and jarvis.microphone_available:
                    jarvis.start_listening_mode()
                    break
                elif choice == "2" and not jarvis.microphone_available:
                    print("Voice mode is not available. Please choose option 1.")
                else:
                    print("Please enter 1 or 2")
                    
            except KeyboardInterrupt:
                print("\nExiting JARVIS...")
                break
    
    except Exception as e:
        print(f"❌ Error initializing JARVIS: {e}")
        print("Make sure all required libraries are installed.")

if __name__ == "__main__":
    main()
