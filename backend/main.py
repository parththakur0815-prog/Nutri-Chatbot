"""
Main entry point for the Nutri-Chatbot application
"""

from chatbot import NutriChatbot
from logs import setup_logger

logger = setup_logger(__name__)


def main():
    """Initialize and run the chatbot"""
    print("=" * 60)
    print("Welcome to Nutri-Chatbot - Your Nutrition Tracker")
    print("=" * 60)
    print("\nStarting chatbot initialization...\n")
    
    try:
        # Initialize the chatbot
        chatbot = NutriChatbot()
        
        # Start conversation loop
        chatbot.start_conversation()
        
    except Exception as e:
        logger.error(f"Error in main: {str(e)}")
        print(f"An error occurred: {str(e)}")


if __name__ == "__main__":
    main()
