"""
Nutrition Tracker to log and track daily meals and nutrition
"""

import json
import os
from datetime import datetime
from logs import setup_logger

logger = setup_logger(__name__)


class NutritionTracker:
    """Tracks daily nutrition intake"""
    
    def __init__(self):
        self.meals_file = "meals_db.json"
        self.meals = self._load_meals()
    
    def _load_meals(self):
        """Load meals from JSON file"""
        if os.path.exists(self.meals_file):
            try:
                with open(self.meals_file, 'r') as f:
                    return json.load(f)
            except Exception as e:
                logger.error(f"Error loading meals: {str(e)}")
                return {}
        return {}
    
    def _save_meals(self):
        """Save meals to JSON file"""
        try:
            with open(self.meals_file, 'w') as f:
                json.dump(self.meals, f, indent=2)
        except Exception as e:
            logger.error(f"Error saving meals: {str(e)}")
    
    def _get_today_date(self):
        """Get today's date as string"""
        return datetime.now().strftime("%Y-%m-%d")
    
    def log_meal(self, meal_name, calories, meal_type="General", user_id="default"):
        """
        Log a meal
        
        Args:
            meal_name: Name of the meal
            calories: Calories in the meal
            meal_type: Type of meal (Breakfast, Lunch, Dinner, Snack)
            user_id: User identifier
        """
        today = self._get_today_date()
        
        if user_id not in self.meals:
            self.meals[user_id] = {}
        
        if today not in self.meals[user_id]:
            self.meals[user_id][today] = []
        
        meal_entry = {
            "meal_name": meal_name,
            "calories": calories,
            "meal_type": meal_type,
            "time": datetime.now().strftime("%H:%M:%S")
        }
        
        self.meals[user_id][today].append(meal_entry)
        self._save_meals()
        
        logger.info(f"Meal logged: {meal_name} ({calories} cal) - {meal_type}")
    
    def get_today_summary(self, user_id="default"):
        """
        Get today's nutrition summary
        
        Returns:
            dict with total meals, calories, and meal details
        """
        today = self._get_today_date()
        
        if user_id not in self.meals or today not in self.meals[user_id]:
            return {
                "total_meals": 0,
                "total_calories": 0,
                "meals_detail": "No meals logged today."
            }
        
        meals = self.meals[user_id][today]
        total_calories = sum(meal["calories"] for meal in meals)
        
        meals_detail = "\n".join([
            f"  • {meal['meal_type']}: {meal['meal_name']} - {meal['calories']} cal ({meal['time']})"
            for meal in meals
        ])
        
        return {
            "total_meals": len(meals),
            "total_calories": total_calories,
            "meals_detail": meals_detail
        }
    
    def get_weekly_summary(self, user_id="default"):
        """
        Get weekly nutrition summary
        
        Returns:
            dict with daily and weekly totals
        """
        if user_id not in self.meals:
            return {}
        
        weekly_data = {}
        user_meals = self.meals[user_id]
        
        for date in sorted(user_meals.keys()):
            daily_calories = sum(meal["calories"] for meal in user_meals[date])
            weekly_data[date] = {
                "meals_count": len(user_meals[date]),
                "total_calories": daily_calories
            }
        
        return weekly_data
    
    def get_meal_history(self, user_id="default", days=7):
        """
        Get meal history for specified number of days
        
        Returns:
            dict with meal history
        """
        if user_id not in self.meals:
            return {}
        
        history = {}
        user_meals = self.meals[user_id]
        
        # Get last 'days' days of data
        dates = sorted(user_meals.keys(), reverse=True)[:days]
        
        for date in sorted(dates):
            history[date] = user_meals[date]
        
        return history
    
    def clear_today_meals(self, user_id="default"):
        """Clear all meals for today"""
        today = self._get_today_date()
        
        if user_id in self.meals and today in self.meals[user_id]:
            del self.meals[user_id][today]
            self._save_meals()
            logger.info(f"Cleared meals for {today}")
    
    def get_average_daily_calories(self, user_id="default", days=7):
        """Calculate average daily calories for last N days"""
        history = self.get_meal_history(user_id, days)
        
        if not history:
            return 0
        
        total = sum(
            sum(meal["calories"] for meal in meals)
            for meals in history.values()
        )
        
        return total / len(history)
