"""
Configuration settings for Nutri-Chatbot
"""

import os

# Application Settings
APP_NAME = "Nutri-Chatbot"
APP_VERSION = "1.0.0"
DEBUG_MODE = True

# Paths
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "data")
LOG_DIR = os.path.join(BASE_DIR, "logs")
DB_DIR = os.path.join(BASE_DIR, "database")

# Create directories if they don't exist
os.makedirs(DATA_DIR, exist_ok=True)
os.makedirs(LOG_DIR, exist_ok=True)
os.makedirs(DB_DIR, exist_ok=True)

# Database Settings
DATABASE_TYPE = "json"  # Options: "json", "sqlite"
SQLITE_DB_PATH = os.path.join(DB_DIR, "nutri_chatbot.db")
JSON_USERS_PATH = os.path.join(DATA_DIR, "users_db.json")
JSON_MEALS_PATH = os.path.join(DATA_DIR, "meals_db.json")

# Logging Settings
LOG_LEVEL = "INFO"
LOG_FILE = os.path.join(LOG_DIR, "app.log")
LOG_FORMAT = "%(asctime)s - %(name)s - %(levelname)s - %(message)s"

# BMI Categories
BMI_CATEGORIES = {
    "underweight": (0, 18.5),
    "normal": (18.5, 24.9),
    "overweight": (25, 29.9),
    "obese": (30, float('inf'))
}

# Calorie Settings
BASE_DAILY_CALORIES = 2000
CALORIE_DEFICIT_WEIGHT_LOSS = 500  # 0.5 kg per week
CALORIE_SURPLUS_WEIGHT_GAIN = 500   # 0.5 kg per week

# Diet Settings
DIET_TYPES = ["Vegetarian", "Non-Vegetarian"]
MEAL_TYPES = ["Breakfast", "Lunch", "Dinner", "Snack"]

# API Settings (if needed for future integration)
API_TIMEOUT = 30
API_RETRIES = 3

# User Session Settings
SESSION_TIMEOUT = 3600  # 1 hour in seconds
MAX_LOGIN_ATTEMPTS = 5

# Nutrition Goals
WEIGHT_LOSS_GOAL = "LOSE_WEIGHT"
WEIGHT_GAIN_GOAL = "GAIN_WEIGHT"
MAINTAIN_GOAL = "MAINTAIN_WEIGHT"

# Daily Nutrition Targets
PROTEIN_PERCENT = 30  # % of daily calories
CARBS_PERCENT = 45    # % of daily calories
FATS_PERCENT = 25     # % of daily calories

print(f"Configuration loaded from {__file__}")
