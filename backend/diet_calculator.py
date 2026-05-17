"""
Diet Calculator to provide recommendations based on user profile
"""

from diet_database import DietDatabase
from logs import setup_logger

logger = setup_logger(__name__)


class DietCalculator:
    """Calculates diet recommendations based on BMI and preferences"""
    
    def __init__(self):
        self.diet_db = DietDatabase()
        
        # BMI categories
        self.BMI_CATEGORIES = {
            "underweight": (0, 18.5),
            "normal": (18.5, 24.9),
            "overweight": (25, 29.9),
            "obese": (30, float('inf'))
        }
    
    def get_bmi_category(self, bmi):
        """Determine BMI category"""
        for category, (min_bmi, max_bmi) in self.BMI_CATEGORIES.items():
            if min_bmi <= bmi < max_bmi:
                return category
        return "obese"
    
    def get_recommendation(self, user_profile):
        """
        Generate diet recommendation based on user profile
        Returns: dict with recommendation details
        """
        bmi = user_profile.get_bmi()
        bmi_category = self.get_bmi_category(bmi)
        
        # Determine goal (lose, gain, maintain)
        if bmi_category in ["underweight"]:
            goal = "GAIN_WEIGHT"
            calorie_adjustment = "+" 
        elif bmi_category in ["overweight", "obese"]:
            goal = "LOSE_WEIGHT"
            calorie_adjustment = "-"
        else:
            goal = "MAINTAIN_WEIGHT"
            calorie_adjustment = "0"
        
        # Select diet type based on preference
        diet_type = "Vegetarian" if user_profile.is_vegetarian() else "Non-Vegetarian"
        
        # Get suggested foods
        suggested_foods = self.diet_db.get_diet_plan(
            goal=goal,
            diet_type=diet_type,
            age_group=self._get_age_group(user_profile.age)
        )
        
        recommendation = {
            "bmi": bmi,
            "status": bmi_category.replace("_", " ").title(),
            "goal": goal.replace("_", " "),
            "diet_type": diet_type,
            "calorie_adjustment": calorie_adjustment,
            "suggested_foods": suggested_foods,
            "base_calories": self._calculate_base_calories(user_profile)
        }
        
        logger.info(f"Recommendation generated for {user_profile.name}: {recommendation['goal']}")
        return recommendation
    
    def _get_age_group(self, age):
        """Categorize age into groups"""
        if age < 18:
            return "teen"
        elif age < 35:
            return "young_adult"
        elif age < 60:
            return "adult"
        else:
            return "senior"
    
    def _calculate_base_calories(self, user_profile):
        """
        Calculate base daily calorie requirement using Mifflin-St Jeor equation
        Returns: estimated daily calorie requirement
        """
        weight = user_profile.weight
        height = user_profile.height
        age = user_profile.age
        gender = user_profile.gender.lower()
        
        if gender in ['m', 'male']:
            bmr = 10 * weight + 6.25 * height - 5 * age + 5
        else:
            bmr = 10 * weight + 6.25 * height - 5 * age - 161
        
        # Assuming moderate activity level (1.55)
        tdee = bmr * 1.55
        return int(tdee)
