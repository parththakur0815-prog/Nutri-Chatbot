"""
Utility functions for the Nutri-Chatbot
"""

import re
from datetime import datetime


def validate_email(email):
    """Validate email format"""
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(pattern, email) is not None


def validate_age(age):
    """Validate age input"""
    try:
        age_int = int(age)
        return 0 < age_int < 150
    except ValueError:
        return False


def validate_weight(weight):
    """Validate weight input"""
    try:
        weight_float = float(weight)
        return 0 < weight_float < 500
    except ValueError:
        return False


def validate_height(height):
    """Validate height input"""
    try:
        height_float = float(height)
        return 0 < height_float < 300
    except ValueError:
        return False


def format_date(date_obj):
    """Format date to readable string"""
    if isinstance(date_obj, str):
        return date_obj
    return date_obj.strftime("%Y-%m-%d %H:%M:%S")


def get_greeting_message(hour=None):
    """Get appropriate greeting based on time"""
    if hour is None:
        hour = datetime.now().hour
    
    if 5 <= hour < 12:
        return "Good Morning!"
    elif 12 <= hour < 17:
        return "Good Afternoon!"
    elif 17 <= hour < 21:
        return "Good Evening!"
    else:
        return "Good Night!"


def calculate_bmi(weight, height):
    """
    Calculate BMI
    
    Args:
        weight: in kg
        height: in cm
    
    Returns:
        BMI value
    """
    height_m = height / 100
    return weight / (height_m ** 2)


def get_bmi_status(bmi):
    """Get BMI category based on value"""
    if bmi < 18.5:
        return "Underweight"
    elif bmi < 24.9:
        return "Normal Weight"
    elif bmi < 29.9:
        return "Overweight"
    else:
        return "Obese"


def calories_for_goal(bmi, goal, gender="M"):
    """
    Calculate calorie recommendation based on goal
    
    Args:
        bmi: BMI value
        goal: "gain", "lose", or "maintain"
        gender: "M" or "F"
    
    Returns:
        Recommended calories
    """
    base_calories = 2000 if gender.upper() == "M" else 1800
    
    if goal.lower() == "gain":
        return int(base_calories * 1.2)
    elif goal.lower() == "lose":
        return int(base_calories * 0.8)
    else:
        return base_calories


def format_meal_display(meal_name, calories, meal_type):
    """Format meal information for display"""
    return f"{meal_type}: {meal_name} ({calories} cal)"


def validate_dietary_preference(pref):
    """Validate dietary preference input"""
    pref_lower = pref.lower().strip()
    return pref_lower in ["veg", "vegetarian", "non-veg", "non-vegetarian"]


def normalize_dietary_preference(pref):
    """Normalize dietary preference to standard format"""
    pref_lower = pref.lower().strip()
    if pref_lower in ["veg", "vegetarian"]:
        return "veg"
    elif pref_lower in ["non-veg", "non-vegetarian"]:
        return "non-veg"
    return pref_lower
