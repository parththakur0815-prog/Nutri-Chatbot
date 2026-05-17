"""
User Profile class to manage user information
"""

from datetime import datetime
from logs import setup_logger

logger = setup_logger(__name__)


class UserProfile:
    """Manages user profile and personal information"""
    
    def __init__(self, name, age, height, weight, gender, dietary_preference):
        self.user_id = self._generate_user_id()
        self.name = name
        self.age = age
        self.height = height  # in cm
        self.weight = weight  # in kg
        self.gender = gender
        self.dietary_preference = dietary_preference.lower()
        self.created_date = datetime.now()
        self.last_updated = datetime.now()
        
        logger.info(f"UserProfile created: {name}")
    
    def _generate_user_id(self):
        """Generate a unique user ID"""
        import uuid
        return str(uuid.uuid4())[:8]
    
    def update_weight(self, new_weight):
        """Update user weight"""
        self.weight = new_weight
        self.last_updated = datetime.now()
        logger.info(f"Weight updated for {self.name}: {new_weight} kg")
    
    def get_bmi(self):
        """Calculate BMI: weight (kg) / (height (m))^2"""
        height_m = self.height / 100
        return self.weight / (height_m ** 2)
    
    def get_profile_summary(self):
        """Return user profile summary"""
        return {
            "user_id": self.user_id,
            "name": self.name,
            "age": self.age,
            "height": self.height,
            "weight": self.weight,
            "gender": self.gender,
            "dietary_preference": self.dietary_preference,
            "bmi": self.get_bmi(),
            "created_date": str(self.created_date)
        }
    
    def is_vegetarian(self):
        """Check if user prefers vegetarian diet"""
        return self.dietary_preference == "veg"
    
    def __str__(self):
        return f"User: {self.name}, Age: {self.age}, Height: {self.height}cm, Weight: {self.weight}kg"
