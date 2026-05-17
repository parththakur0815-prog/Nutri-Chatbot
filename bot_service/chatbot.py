"""
Main Chatbot class for handling user interactions
"""

from user_profile import UserProfile
from diet_calculator import DietCalculator
from nutrition_tracker import NutritionTracker
from logs import setup_logger

logger = setup_logger(__name__)


class NutriChatbot:
    """Main chatbot class for nutrition tracking and recommendations"""
    
    def __init__(self):
        self.user_profile = None
        self.diet_calculator = DietCalculator()
        self.nutrition_tracker = NutritionTracker()
        self.conversation_state = "greeting"
        
    def start_conversation(self):
        """Start the main conversation loop"""
        self._greet_user()
        self._get_user_profile()
        self._main_menu()
        
    def _greet_user(self):
        """Initial greeting and setup"""
        print("\nPlease provide your basic information to get started.\n")
        
    def _get_user_profile(self):
        """Collect user profile information"""
        print("Let's create your profile:\n")
        
        name = input("Enter your name: ").strip()
        
        try:
            age = int(input("Enter your age: "))
            height = float(input("Enter your height (in cm): "))
            weight = float(input("Enter your weight (in kg): "))
            gender = input("Enter your gender (M/F/Other): ").strip()
            dietary_pref = input("Do you prefer Vegetarian or Non-Vegetarian diet? (Veg/Non-Veg): ").strip()
            
            self.user_profile = UserProfile(
                name=name,
                age=age,
                height=height,
                weight=weight,
                gender=gender,
                dietary_preference=dietary_pref
            )
            
            logger.info(f"User profile created for {name}")
            print(f"\n✓ Profile created successfully for {name}!\n")
            
        except ValueError as e:
            logger.error(f"Invalid input: {str(e)}")
            print("Invalid input. Please try again.")
            self._get_user_profile()
    
    def _main_menu(self):
        """Display main menu and handle user choices"""
        while True:
            print("\n" + "=" * 60)
            print("MAIN MENU")
            print("=" * 60)
            print("1. Get Diet Recommendation")
            print("2. Log Today's Meal")
            print("3. View Nutrition Tracker")
            print("4. Update Profile")
            print("5. Exit")
            print("=" * 60)
            
            choice = input("\nSelect an option (1-5): ").strip()
            
            if choice == "1":
                self._show_diet_recommendation()
            elif choice == "2":
                self._log_meal()
            elif choice == "3":
                self._view_nutrition_tracker()
            elif choice == "4":
                self._update_profile()
            elif choice == "5":
                print("\nThank you for using Nutri-Chatbot. Goodbye!")
                break
            else:
                print("Invalid choice. Please select 1-5.")
    
    def _show_diet_recommendation(self):
        """Calculate and show diet recommendation"""
        if not self.user_profile:
            print("Please create a profile first.")
            return
        
        recommendation = self.diet_calculator.get_recommendation(self.user_profile)
        
        print("\n" + "=" * 60)
        print("DIET RECOMMENDATION")
        print("=" * 60)
        print(f"\nUser: {self.user_profile.name}")
        print(f"BMI: {recommendation['bmi']:.2f}")
        print(f"Status: {recommendation['status']}")
        print(f"Goal: {recommendation['goal']}")
        print(f"Recommended Diet: {recommendation['diet_type']}")
        print(f"\nSuggested Foods:\n{recommendation['suggested_foods']}")
        print("=" * 60)
    
    def _log_meal(self):
        """Log a meal for the user"""
        print("\n" + "-" * 60)
        print("LOG MEAL")
        print("-" * 60)
        
        meal_name = input("Enter meal name: ").strip()
        calories = input("Enter approximate calories: ").strip()
        meal_type = input("Type (Breakfast/Lunch/Dinner/Snack): ").strip()
        
        try:
            self.nutrition_tracker.log_meal(
                meal_name=meal_name,
                calories=float(calories),
                meal_type=meal_type
            )
            print("✓ Meal logged successfully!")
        except ValueError:
            print("Invalid input. Please enter valid data.")
    
    def _view_nutrition_tracker(self):
        """Display nutrition tracking information"""
        tracker_data = self.nutrition_tracker.get_today_summary()
        
        print("\n" + "=" * 60)
        print("TODAY'S NUTRITION SUMMARY")
        print("=" * 60)
        print(f"Total Meals Logged: {tracker_data['total_meals']}")
        print(f"Total Calories: {tracker_data['total_calories']}")
        print(f"\nMeals:\n{tracker_data['meals_detail']}")
        print("=" * 60)
    
    def _update_profile(self):
        """Update user profile information"""
        print("\n" + "-" * 60)
        print("UPDATE PROFILE")
        print("-" * 60)
        
        try:
            weight = float(input(f"Enter new weight (current: {self.user_profile.weight} kg): "))
            self.user_profile.weight = weight
            logger.info(f"Profile updated for {self.user_profile.name}")
            print("✓ Profile updated successfully!")
        except ValueError:
            print("Invalid input.")
