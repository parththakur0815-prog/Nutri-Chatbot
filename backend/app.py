"""
Flask Backend Application for Nutri-Chatbot
Main API server with routes and endpoints
"""

from flask import Flask, render_template, request, jsonify, session
from flask_cors import CORS
import json
import os
from datetime import datetime, timedelta
from user_profile import UserProfile
from diet_calculator import DietCalculator
from nutrition_tracker import NutritionTracker
from logs import setup_logger

logger = setup_logger(__name__)

app = Flask(__name__, template_folder='../frontend', static_folder='../frontend', static_url_path='/')
app.secret_key = 'nutri-chatbot-secret-key-2024'
CORS(app)

# Initialize components
diet_calculator = DietCalculator()
nutrition_tracker = NutritionTracker()

# Store user profiles in memory (in production, use database)
users_data = {}


# ==================== HELPER FUNCTIONS ====================

def load_users_from_file():
    """Load users from JSON file"""
    if os.path.exists('data/users_db.json'):
        try:
            with open('data/users_db.json', 'r') as f:
                return json.load(f)
        except:
            return {}
    return {}


def save_users_to_file(users):
    """Save users to JSON file"""
    os.makedirs('data', exist_ok=True)
    with open('data/users_db.json', 'w') as f:
        json.dump(users, f, indent=2)


def get_user_from_session():
    """Get current user from session"""
    if 'user_id' in session:
        return users_data.get(session['user_id'])
    return None


# ==================== FRONTEND ROUTES ====================

@app.route('/')
def index():
    """Main page"""
    return render_template('index.html')


@app.route('/dashboard')
def dashboard():
    """Dashboard page"""
    return render_template('dashboard.html')


@app.route('/profile')
def profile():
    """Profile page"""
    return render_template('profile.html')


@app.route('/tracker')
def tracker():
    """Tracker page"""
    return render_template('tracker.html')


@app.route('/recommendations')
def recommendations():
    """Recommendations page"""
    return render_template('recommendations.html')


# ==================== API ENDPOINTS - USER MANAGEMENT ====================

@app.route('/api/register', methods=['POST'])
def register():
    """Register a new user"""
    try:
        data = request.json
        
        # Validation
        if not all(k in data for k in ['name', 'age', 'height', 'weight', 'gender', 'dietary_pref']):
            return jsonify({'success': False, 'message': 'Missing required fields'}), 400
        
        # Create user profile
        user = UserProfile(
            name=data['name'],
            age=int(data['age']),
            height=float(data['height']),
            weight=float(data['weight']),
            gender=data['gender'],
            dietary_preference=data['dietary_pref']
        )
        
        # Store user
        users_data[user.user_id] = {
            'profile': user.get_profile_summary(),
            'created_date': datetime.now().isoformat()
        }
        
        save_users_to_file(users_data)
        session['user_id'] = user.user_id
        
        logger.info(f"New user registered: {user.name} ({user.user_id})")
        
        return jsonify({
            'success': True,
            'message': 'Registration successful!',
            'user_id': user.user_id
        }), 201
    
    except ValueError as e:
        return jsonify({'success': False, 'message': f'Invalid input: {str(e)}'}), 400
    except Exception as e:
        logger.error(f"Registration error: {str(e)}")
        return jsonify({'success': False, 'message': 'Server error'}), 500


@app.route('/api/profile', methods=['GET'])
def get_profile():
    """Get current user profile"""
    try:
        if 'user_id' not in session:
            return jsonify({'success': False, 'message': 'Not authenticated'}), 401
        
        user_data = users_data.get(session['user_id'])
        if not user_data:
            return jsonify({'success': False, 'message': 'User not found'}), 404
        
        return jsonify({
            'success': True,
            'profile': user_data['profile']
        }), 200
    
    except Exception as e:
        logger.error(f"Get profile error: {str(e)}")
        return jsonify({'success': False, 'message': 'Server error'}), 500


@app.route('/api/profile/update', methods=['PUT'])
def update_profile():
    """Update user profile"""
    try:
        if 'user_id' not in session:
            return jsonify({'success': False, 'message': 'Not authenticated'}), 401
        
        data = request.json
        user_id = session['user_id']
        
        if user_id not in users_data:
            return jsonify({'success': False, 'message': 'User not found'}), 404
        
        # Update profile fields
        profile = users_data[user_id]['profile']
        
        if 'weight' in data:
            profile['weight'] = float(data['weight'])
        if 'height' in data:
            profile['height'] = float(data['height'])
        if 'age' in data:
            profile['age'] = int(data['age'])
        
        # Recalculate BMI
        height_m = profile['height'] / 100
        profile['bmi'] = profile['weight'] / (height_m ** 2)
        
        save_users_to_file(users_data)
        
        logger.info(f"Profile updated for user: {user_id}")
        
        return jsonify({
            'success': True,
            'message': 'Profile updated successfully!',
            'profile': profile
        }), 200
    
    except Exception as e:
        logger.error(f"Update profile error: {str(e)}")
        return jsonify({'success': False, 'message': 'Server error'}), 500


# ==================== API ENDPOINTS - DIET RECOMMENDATIONS ====================

@app.route('/api/recommendation', methods=['GET'])
def get_recommendation():
    """Get diet recommendation for current user"""
    try:
        if 'user_id' not in session:
            return jsonify({'success': False, 'message': 'Not authenticated'}), 401
        
        user_data = users_data.get(session['user_id'])
        if not user_data:
            return jsonify({'success': False, 'message': 'User not found'}), 404
        
        profile = user_data['profile']
        
        # Create UserProfile object for recommendation
        user = UserProfile(
            name=profile['name'],
            age=profile['age'],
            height=profile['height'],
            weight=profile['weight'],
            gender=profile['gender'],
            dietary_preference=profile['dietary_preference']
        )
        
        recommendation = diet_calculator.get_recommendation(user)
        
        return jsonify({
            'success': True,
            'recommendation': {
                'bmi': round(recommendation['bmi'], 2),
                'status': recommendation['status'],
                'goal': recommendation['goal'],
                'diet_type': recommendation['diet_type'],
                'base_calories': recommendation['base_calories'],
                'suggested_foods': recommendation['suggested_foods']
            }
        }), 200
    
    except Exception as e:
        logger.error(f"Recommendation error: {str(e)}")
        return jsonify({'success': False, 'message': 'Server error'}), 500


# ==================== API ENDPOINTS - MEAL LOGGING ====================

@app.route('/api/meal/log', methods=['POST'])
def log_meal():
    """Log a meal for the user"""
    try:
        if 'user_id' not in session:
            return jsonify({'success': False, 'message': 'Not authenticated'}), 401
        
        data = request.json
        user_id = session['user_id']
        
        # Validation
        if not all(k in data for k in ['meal_name', 'calories', 'meal_type']):
            return jsonify({'success': False, 'message': 'Missing required fields'}), 400
        
        nutrition_tracker.log_meal(
            meal_name=data['meal_name'],
            calories=float(data['calories']),
            meal_type=data['meal_type'],
            user_id=user_id
        )
        
        logger.info(f"Meal logged for user {user_id}: {data['meal_name']}")
        
        return jsonify({
            'success': True,
            'message': 'Meal logged successfully!'
        }), 201
    
    except ValueError as e:
        return jsonify({'success': False, 'message': f'Invalid input: {str(e)}'}), 400
    except Exception as e:
        logger.error(f"Log meal error: {str(e)}")
        return jsonify({'success': False, 'message': 'Server error'}), 500


@app.route('/api/meals/today', methods=['GET'])
def get_today_meals():
    """Get today's meals for current user"""
    try:
        if 'user_id' not in session:
            return jsonify({'success': False, 'message': 'Not authenticated'}), 401
        
        user_id = session['user_id']
        summary = nutrition_tracker.get_today_summary(user_id)
        
        return jsonify({
            'success': True,
            'summary': summary
        }), 200
    
    except Exception as e:
        logger.error(f"Get today meals error: {str(e)}")
        return jsonify({'success': False, 'message': 'Server error'}), 500


@app.route('/api/meals/history', methods=['GET'])
def get_meal_history():
    """Get meal history for current user"""
    try:
        if 'user_id' not in session:
            return jsonify({'success': False, 'message': 'Not authenticated'}), 401
        
        user_id = session['user_id']
        days = request.args.get('days', 7, type=int)
        
        history = nutrition_tracker.get_meal_history(user_id, days)
        
        return jsonify({
            'success': True,
            'history': history
        }), 200
    
    except Exception as e:
        logger.error(f"Get meal history error: {str(e)}")
        return jsonify({'success': False, 'message': 'Server error'}), 500


@app.route('/api/meals/weekly-summary', methods=['GET'])
def get_weekly_summary():
    """Get weekly nutrition summary"""
    try:
        if 'user_id' not in session:
            return jsonify({'success': False, 'message': 'Not authenticated'}), 401
        
        user_id = session['user_id']
        summary = nutrition_tracker.get_weekly_summary(user_id)
        avg_calories = nutrition_tracker.get_average_daily_calories(user_id)
        
        return jsonify({
            'success': True,
            'weekly_summary': summary,
            'average_daily_calories': round(avg_calories, 2)
        }), 200
    
    except Exception as e:
        logger.error(f"Get weekly summary error: {str(e)}")
        return jsonify({'success': False, 'message': 'Server error'}), 500


# ==================== API ENDPOINTS - SESSION ====================

@app.route('/api/session/check', methods=['GET'])
def check_session():
    """Check if user is logged in"""
    if 'user_id' in session:
        user_data = users_data.get(session['user_id'])
        if user_data:
            return jsonify({
                'success': True,
                'logged_in': True,
                'user_name': user_data['profile']['name']
            }), 200
    
    return jsonify({
        'success': True,
        'logged_in': False
    }), 200


@app.route('/api/session/logout', methods=['POST'])
def logout():
    """Logout user"""
    session.clear()
    return jsonify({'success': True, 'message': 'Logged out successfully'}), 200


# ==================== ERROR HANDLERS ====================

@app.errorhandler(404)
def not_found(error):
    """Handle 404 errors"""
    return jsonify({'success': False, 'message': 'Resource not found'}), 404


@app.errorhandler(500)
def internal_error(error):
    """Handle 500 errors"""
    logger.error(f"Internal server error: {str(error)}")
    return jsonify({'success': False, 'message': 'Internal server error'}), 500


# ==================== APPLICATION STARTUP ====================

if __name__ == '__main__':
    # Load existing users
    users_data = load_users_from_file()
    
    logger.info("Starting Nutri-Chatbot Flask Application")
    print("\n" + "="*60)
    print("Nutri-Chatbot Web Application")
    print("="*60)
    print("\nServer running at: http://localhost:5000")
    print("Press Ctrl+C to stop the server\n")
    
    app.run(debug=True, host='localhost', port=5000)
