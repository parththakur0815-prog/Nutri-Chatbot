"""
Diet Database for managing diet plans and recommendations
"""

import json
import os
from logs import setup_logger

logger = setup_logger(__name__)


class DietDatabase:
    """Manages diet plans and food recommendations"""
    
    def __init__(self):
        self.diet_plans_file = "diet_plans.json"
        self.diet_plans = self._load_diet_plans()
    
    def _load_diet_plans(self):
        """Load diet plans from JSON file"""
        if os.path.exists(self.diet_plans_file):
            try:
                with open(self.diet_plans_file, 'r') as f:
                    return json.load(f)
            except Exception as e:
                logger.error(f"Error loading diet plans: {str(e)}")
                return self._get_default_plans()
        else:
            # Create default plans if file doesn't exist
            plans = self._get_default_plans()
            self._save_diet_plans(plans)
            return plans
    
    def _save_diet_plans(self, plans):
        """Save diet plans to JSON file"""
        try:
            with open(self.diet_plans_file, 'w') as f:
                json.dump(plans, f, indent=2)
        except Exception as e:
            logger.error(f"Error saving diet plans: {str(e)}")
    
    def _get_default_plans(self):
        """Return default diet plans"""
        return {
            "LOSE_WEIGHT": {
                "Vegetarian": {
                    "description": "High protein, low calorie vegetarian diet",
                    "foods": [
                        "Lentils (100g - 116 cal)",
                        "Chickpeas (100g - 164 cal)",
                        "Tofu (100g - 76 cal)",
                        "Paneer (100g - 265 cal)",
                        "Greek Yogurt (100g - 59 cal)",
                        "Spinach (100g - 23 cal)",
                        "Broccoli (100g - 34 cal)",
                        "Cauliflower (100g - 25 cal)",
                        "Mushrooms (100g - 22 cal)",
                        "Almonds (30g - 164 cal)"
                    ],
                    "daily_calories": 1800,
                    "meals_per_day": 5
                },
                "Non-Vegetarian": {
                    "description": "Lean protein, low calorie non-vegetarian diet",
                    "foods": [
                        "Chicken Breast (100g - 165 cal)",
                        "Fish (100g - 82 cal)",
                        "Egg White (1 - 17 cal)",
                        "Turkey (100g - 135 cal)",
                        "Lean Beef (100g - 180 cal)",
                        "Broccoli (100g - 34 cal)",
                        "Green Beans (100g - 31 cal)",
                        "Carrots (100g - 41 cal)",
                        "Brown Rice (100g - 111 cal)",
                        "Sweet Potato (100g - 86 cal)"
                    ],
                    "daily_calories": 2000,
                    "meals_per_day": 5
                }
            },
            "GAIN_WEIGHT": {
                "Vegetarian": {
                    "description": "High calorie, protein-rich vegetarian diet",
                    "foods": [
                        "Peanut Butter (2 tbsp - 188 cal)",
                        "Almonds (100g - 579 cal)",
                        "Whole Milk (1 cup - 149 cal)",
                        "Paneer (100g - 265 cal)",
                        "Chickpeas (100g - 164 cal)",
                        "Avocado (1 fruit - 234 cal)",
                        "Olive Oil (1 tbsp - 119 cal)",
                        "Whole Wheat Bread (1 slice - 80 cal)",
                        "Banana (1 medium - 105 cal)",
                        "Cheese (100g - 410 cal)"
                    ],
                    "daily_calories": 2800,
                    "meals_per_day": 5
                },
                "Non-Vegetarian": {
                    "description": "High calorie, protein-rich non-vegetarian diet",
                    "foods": [
                        "Salmon (100g - 208 cal)",
                        "Chicken Thigh (100g - 209 cal)",
                        "Whole Eggs (1 large - 70 cal)",
                        "Beef (100g - 250 cal)",
                        "Whole Milk (1 cup - 149 cal)",
                        "Olive Oil (1 tbsp - 119 cal)",
                        "Peanut Butter (2 tbsp - 188 cal)",
                        "Brown Rice (100g - 111 cal)",
                        "Banana (1 medium - 105 cal)",
                        "Cheese (100g - 410 cal)"
                    ],
                    "daily_calories": 3000,
                    "meals_per_day": 5
                }
            },
            "MAINTAIN_WEIGHT": {
                "Vegetarian": {
                    "description": "Balanced vegetarian diet",
                    "foods": [
                        "Lentils (100g - 116 cal)",
                        "Paneer (100g - 265 cal)",
                        "Greek Yogurt (100g - 59 cal)",
                        "Chickpeas (100g - 164 cal)",
                        "Spinach (100g - 23 cal)",
                        "Broccoli (100g - 34 cal)",
                        "Brown Rice (100g - 111 cal)",
                        "Almonds (30g - 164 cal)",
                        "Olive Oil (1 tbsp - 119 cal)",
                        "Whole Wheat Bread (1 slice - 80 cal)"
                    ],
                    "daily_calories": 2200,
                    "meals_per_day": 3
                },
                "Non-Vegetarian": {
                    "description": "Balanced non-vegetarian diet",
                    "foods": [
                        "Chicken Breast (100g - 165 cal)",
                        "Fish (100g - 82 cal)",
                        "Eggs (1 large - 70 cal)",
                        "Lean Beef (100g - 180 cal)",
                        "Broccoli (100g - 34 cal)",
                        "Sweet Potato (100g - 86 cal)",
                        "Brown Rice (100g - 111 cal)",
                        "Olive Oil (1 tbsp - 119 cal)",
                        "Banana (1 medium - 105 cal)",
                        "Almonds (30g - 164 cal)"
                    ],
                    "daily_calories": 2400,
                    "meals_per_day": 3
                }
            }
        }
    
    def get_diet_plan(self, goal, diet_type, age_group):
        """
        Get diet plan based on goal, diet type, and age group
        Returns: formatted string with diet recommendations
        """
        try:
            plan = self.diet_plans.get(goal, {}).get(diet_type, {})
            
            foods = "\n".join([f"  • {food}" for food in plan.get("foods", [])])
            
            recommendation = f"""
Goal: {goal.replace('_', ' ')}
Diet Type: {diet_type}
Daily Calories: {plan.get('daily_calories', 2000)}

Recommended Foods:
{foods}

Tips:
  • Eat {plan.get('meals_per_day', 3)} meals per day
  • Stay hydrated (8-10 glasses of water daily)
  • Include fiber-rich foods
  • Avoid processed foods and excess sugar
  • Regular exercise is recommended
            """
            
            return recommendation
        except Exception as e:
            logger.error(f"Error getting diet plan: {str(e)}")
            return "Unable to generate diet plan. Please try again."
    
    def add_food_to_plan(self, goal, diet_type, food_item):
        """Add a food item to a diet plan"""
        try:
            if goal in self.diet_plans and diet_type in self.diet_plans[goal]:
                self.diet_plans[goal][diet_type]["foods"].append(food_item)
                self._save_diet_plans(self.diet_plans)
                logger.info(f"Food added: {food_item} to {goal} - {diet_type}")
        except Exception as e:
            logger.error(f"Error adding food: {str(e)}")
