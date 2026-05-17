"""
NLP Module for natural language processing in Nutri-Chatbot
"""

import re
from logs import setup_logger

logger = setup_logger(__name__)


class NLPProcessor:
    """Natural Language Processing for user inputs"""
    
    def __init__(self):
        self.intents = {
            "diet_advice": ["diet", "what should i eat", "meal", "food", "recommendation"],
            "weight_management": ["weight", "lose", "gain", "slim", "fat", "diet plan"],
            "nutrition_info": ["calories", "protein", "carbs", "fat", "nutrition"],
            "logging": ["log", "record", "add meal", "eat", "had"],
            "tracking": ["track", "history", "progress", "summary"],
            "goal_setting": ["goal", "target", "objective"]
        }
    
    def extract_intent(self, user_input):
        """
        Extract user intent from input
        
        Args:
            user_input: Raw user input string
        
        Returns:
            tuple: (intent, confidence)
        """
        user_input_lower = user_input.lower()
        
        intent_scores = {}
        
        for intent, keywords in self.intents.items():
            score = sum(
                user_input_lower.count(keyword) 
                for keyword in keywords
            )
            if score > 0:
                intent_scores[intent] = score
        
        if not intent_scores:
            return "unknown", 0.0
        
        best_intent = max(intent_scores, key=intent_scores.get)
        confidence = intent_scores[best_intent] / len(user_input.split())
        
        return best_intent, min(confidence, 1.0)
    
    def extract_entities(self, user_input):
        """
        Extract entities (numbers, dates, foods) from user input
        
        Returns:
            dict with extracted entities
        """
        entities = {
            "numbers": self._extract_numbers(user_input),
            "foods": self._extract_foods(user_input),
            "units": self._extract_units(user_input)
        }
        
        return entities
    
    def _extract_numbers(self, text):
        """Extract numbers from text"""
        numbers = re.findall(r'\d+\.?\d*', text)
        return [float(n) for n in numbers]
    
    def _extract_foods(self, text):
        """Extract food names from text"""
        common_foods = [
            "rice", "chicken", "fish", "vegetables", "fruits", "milk",
            "bread", "meat", "dal", "curry", "vegetables", "salad",
            "apple", "banana", "orange", "spinach", "broccoli", "carrot"
        ]
        
        found_foods = []
        text_lower = text.lower()
        
        for food in common_foods:
            if food in text_lower:
                found_foods.append(food)
        
        return found_foods
    
    def _extract_units(self, text):
        """Extract measurement units from text"""
        units = {
            "weight": re.findall(r'\d+\s?(kg|g|lbs)', text),
            "height": re.findall(r'\d+\s?(cm|m|inch)', text),
            "volume": re.findall(r'\d+\s?(ml|l|cup)', text),
            "calories": re.findall(r'\d+\s?(cal|kcal)', text)
        }
        
        return units
    
    def preprocess_input(self, user_input):
        """
        Preprocess user input
        
        Returns:
            Cleaned user input
        """
        # Remove extra whitespace
        text = ' '.join(user_input.split())
        
        # Convert to lowercase
        text = text.lower()
        
        # Remove punctuation (except for numbers)
        text = re.sub(r'[^\w\s\d]', '', text)
        
        return text
    
    def is_valid_input(self, user_input):
        """Check if input is valid"""
        if not user_input or len(user_input.strip()) == 0:
            return False
        if len(user_input) > 500:
            return False
        return True
    
    def get_response_template(self, intent):
        """Get response template based on intent"""
        templates = {
            "diet_advice": "Based on your profile, I recommend {}",
            "weight_management": "For weight management, {}",
            "nutrition_info": "Here's the nutrition information: {}",
            "logging": "Got it! I've logged your meal: {}",
            "tracking": "Here's your nutrition summary: {}",
            "goal_setting": "Let's set your goal to: {}"
        }
        
        return templates.get(intent, "I understand you're asking about: {}")


class Conversation:
    """Manage conversation context"""
    
    def __init__(self):
        self.history = []
        self.context = {}
    
    def add_to_history(self, role, message):
        """Add message to conversation history"""
        self.history.append({
            "role": role,
            "message": message
        })
    
    def get_context(self, key):
        """Get context value"""
        return self.context.get(key)
    
    def set_context(self, key, value):
        """Set context value"""
        self.context[key] = value
    
    def get_history(self, limit=10):
        """Get recent conversation history"""
        return self.history[-limit:]
