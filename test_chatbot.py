"""
Unit tests for Nutri-Chatbot
"""

import unittest
from user_profile import UserProfile
from diet_calculator import DietCalculator
from nutrition_tracker import NutritionTracker
from utils import (
    validate_age, validate_weight, validate_height,
    calculate_bmi, get_bmi_status
)


class TestUserProfile(unittest.TestCase):
    """Test cases for UserProfile class"""
    
    def setUp(self):
        self.user = UserProfile(
            name="John Doe",
            age=30,
            height=175,
            weight=70,
            gender="M",
            dietary_preference="Non-Veg"
        )
    
    def test_user_creation(self):
        self.assertEqual(self.user.name, "John Doe")
        self.assertEqual(self.user.age, 30)
    
    def test_bmi_calculation(self):
        bmi = self.user.get_bmi()
        expected_bmi = 70 / (1.75 ** 2)
        self.assertAlmostEqual(bmi, expected_bmi, places=2)
    
    def test_is_vegetarian(self):
        self.assertFalse(self.user.is_vegetarian())
        
        user_veg = UserProfile(
            name="Jane Doe",
            age=25,
            height=160,
            weight=55,
            gender="F",
            dietary_preference="Veg"
        )
        self.assertTrue(user_veg.is_vegetarian())
    
    def test_weight_update(self):
        self.user.update_weight(75)
        self.assertEqual(self.user.weight, 75)


class TestDietCalculator(unittest.TestCase):
    """Test cases for DietCalculator class"""
    
    def setUp(self):
        self.calc = DietCalculator()
        self.user = UserProfile(
            name="Test User",
            age=30,
            height=175,
            weight=80,
            gender="M",
            dietary_preference="Veg"
        )
    
    def test_bmi_category(self):
        bmi = self.user.get_bmi()
        category = self.calc.get_bmi_category(bmi)
        self.assertIn(category, ["underweight", "normal", "overweight", "obese"])
    
    def test_recommendation_generation(self):
        recommendation = self.calc.get_recommendation(self.user)
        self.assertIn("bmi", recommendation)
        self.assertIn("status", recommendation)
        self.assertIn("goal", recommendation)
        self.assertIn("diet_type", recommendation)


class TestNutritionTracker(unittest.TestCase):
    """Test cases for NutritionTracker class"""
    
    def setUp(self):
        self.tracker = NutritionTracker()
    
    def test_meal_logging(self):
        self.tracker.log_meal("Lunch", 500, "Lunch")
        summary = self.tracker.get_today_summary()
        self.assertEqual(summary["total_meals"], 1)
        self.assertEqual(summary["total_calories"], 500)
    
    def test_multiple_meals(self):
        self.tracker.clear_today_meals()
        self.tracker.log_meal("Breakfast", 300, "Breakfast")
        self.tracker.log_meal("Lunch", 500, "Lunch")
        self.tracker.log_meal("Dinner", 400, "Dinner")
        
        summary = self.tracker.get_today_summary()
        self.assertEqual(summary["total_meals"], 3)
        self.assertEqual(summary["total_calories"], 1200)


class TestUtilityFunctions(unittest.TestCase):
    """Test cases for utility functions"""
    
    def test_validate_age(self):
        self.assertTrue(validate_age(25))
        self.assertTrue(validate_age(80))
        self.assertFalse(validate_age(0))
        self.assertFalse(validate_age(150))
        self.assertFalse(validate_age("abc"))
    
    def test_validate_weight(self):
        self.assertTrue(validate_weight(70))
        self.assertTrue(validate_weight(50.5))
        self.assertFalse(validate_weight(-10))
        self.assertFalse(validate_weight(500))
    
    def test_validate_height(self):
        self.assertTrue(validate_height(175))
        self.assertTrue(validate_height(150.5))
        self.assertFalse(validate_height(0))
        self.assertFalse(validate_height(300))
    
    def test_calculate_bmi(self):
        bmi = calculate_bmi(70, 175)
        expected = 70 / (1.75 ** 2)
        self.assertAlmostEqual(bmi, expected, places=2)
    
    def test_get_bmi_status(self):
        self.assertEqual(get_bmi_status(17), "Underweight")
        self.assertEqual(get_bmi_status(22), "Normal Weight")
        self.assertEqual(get_bmi_status(27), "Overweight")
        self.assertEqual(get_bmi_status(32), "Obese")


if __name__ == "__main__":
    unittest.main()
