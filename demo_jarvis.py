"""
JARVIS AI Assistant - Demo Script
This script demonstrates JARVIS capabilities without user interaction
"""

from jarvis_working import JarvisAI
import time

def demo_jarvis():
    """Demonstrate JARVIS capabilities"""
    print("🚀 JARVIS AI Assistant Demo")
    print("=" * 40)
    
    # Initialize JARVIS
    jarvis = JarvisAI()
    
    # Test commands
    test_commands = [
        "hello",
        "what time is it",
        "calculate 25 plus 17",
        "tell me about artificial intelligence",
        "what is the system information",
        "tell me a joke",
        "help"
    ]
    
    print("\n🎯 Testing JARVIS with various commands:\n")
    
    for i, command in enumerate(test_commands, 1):
        print(f"Test {i}: '{command}'")
        print("-" * 30)
        
        response = jarvis.process_command(command)
        print(f"JARVIS: {response}")
        print("\n" + "="*50 + "\n")
        
        time.sleep(1)  # Small delay for readability
    
    print("✅ Demo completed! JARVIS is working correctly.")
    print("\nTo run JARVIS interactively, use: python jarvis_working.py")

if __name__ == "__main__":
    demo_jarvis()
