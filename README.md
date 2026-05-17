# 🍎 Nutri-Chatbot - Daily Nutrition Tracker

A comprehensive Python web application for tracking daily nutrition and receiving personalized diet recommendations based on your health profile (height, weight, age, and dietary preferences).

## Features

✅ **User Profile Management** - Create and manage your health profile
✅ **BMI Calculation** - Automatic BMI calculation based on height and weight
✅ **Personalized Diet Recommendations** - Get diet plans tailored to your needs
✅ **Meal Tracking** - Log meals throughout the day and track calories
✅ **Weight Management Goals** - Recommendations for weight loss, gain, or maintenance
✅ **Diet Preferences** - Support for both vegetarian and non-vegetarian diets
✅ **Weekly Summary** - View nutrition statistics over time
✅ **Beautiful Web Interface** - Modern, responsive UI built with HTML/CSS/JavaScript
✅ **Comprehensive Backend** - Python Flask backend with RESTful API

## Project Structure

```
Nutri-Chatbot/
├── app.py                      # Flask web server
├── chatbot.py                  # Main chatbot logic
├── user_profile.py             # User profile management
├── diet_calculator.py          # BMI and diet recommendation engine
├── diet_database.py            # Diet plans database
├── nutrition_tracker.py        # Meal logging and tracking
├── database.py                 # Database management
├── nlp_module.py              # Natural Language Processing
├── api_handler.py             # External API integration
├── utils.py                   # Utility functions
├── config.py                  # Configuration settings
├── logs.py                    # Logging setup
├── requirements.txt           # Python dependencies
├── templates/                 # HTML templates
│   ├── index.html            # Home page
│   ├── dashboard.html        # Dashboard
│   ├── profile.html          # Profile management
│   ├── tracker.html          # Meal tracker
│   └── recommendations.html  # Diet recommendations
├── static/                    # Frontend assets
│   ├── css/
│   │   └── style.css         # Main stylesheet
│   ├── js/
│   │   ├── api.js           # API functions
│   │   └── main.js          # UI functions
│   └── images/              # Image assets
└── README.md                # This file
```

## Installation & Setup

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)

### Step 1: Install Dependencies

```bash
pip install -r requirements.txt
```

Key dependencies:
- Flask 2.3.0+ - Web framework
- Flask-CORS 4.0.0+ - CORS support
- Python standard libraries (sqlite3, json)

### Step 2: Run the Application

```bash
python app.py
```

The application will start on `http://localhost:5000`

### Step 3: Access the Web Interface

Open your browser and navigate to:
```
http://localhost:5000
```

## Usage Guide

### 1. Create Your Profile
- Go to the home page
- Fill in your details:
  - Full name
  - Age
  - Height (in cm)
  - Weight (in kg)
  - Gender
  - Diet preference (Vegetarian/Non-Vegetarian)
- Click "Create Profile & Get Started"

### 2. View Dashboard
- See your profile summary
- Check today's nutrition intake
- View weekly calorie trends
- Access quick actions

### 3. Get Recommendations
- View personalized diet recommendations
- Based on your BMI and health goals
- Understand recommended foods for your diet type
- Learn about nutrition breakdown

### 4. Log Meals
- Go to Tracker page
- Enter meal details (name, type, calories)
- View today's summary
- Check weekly history

### 5. Manage Profile
- Update weight, height, or age anytime
- View health metrics
- Check BMI status

## File Descriptions

### Backend Files

**app.py**
- Flask web server
- Routes for all pages
- RESTful API endpoints
- Session management

**user_profile.py**
- UserProfile class
- BMI calculation
- Profile management

**diet_calculator.py**
- DietCalculator class
- BMI categorization
- Recommendation generation
- Calorie calculation

**diet_database.py**
- DietDatabase class
- Diet plans storage
- Food recommendations

**nutrition_tracker.py**
- NutritionTracker class
- Meal logging
- Daily/weekly summaries
- Calorie tracking

**database.py**
- Database abstraction layer
- SQLite support
- JSON file management
- User data persistence

**config.py**
- Application settings
- Database configuration
- Calorie recommendations
- BMI categories

**logs.py**
- Logging configuration
- Application logging
- Error tracking

### Frontend Files

**templates/index.html**
- Home page
- Registration form
- Feature overview
- Getting started guide

**templates/dashboard.html**
- Main dashboard
- Profile display
- Quick statistics
- Recent meals

**templates/profile.html**
- Profile information
- Update form
- Health metrics
- BMI information

**templates/tracker.html**
- Meal logging form
- Today's summary
- Weekly statistics
- Meal history

**templates/recommendations.html**
- Personalized recommendations
- Nutrition tips
- Food groups guide
- BMI categories table

**static/css/style.css**
- Beautiful styling
- Responsive design
- Modern UI components
- Animations

**static/js/api.js**
- API endpoint functions
- User authentication
- Profile management
- Meal operations

**static/js/main.js**
- UI functions
- Data display logic
- Event handling
- Page initialization

## API Endpoints

### Authentication
- `POST /api/register` - Register new user
- `GET /api/session/check` - Check login status
- `POST /api/session/logout` - Logout user

### Profile
- `GET /api/profile` - Get user profile
- `PUT /api/profile/update` - Update profile

### Recommendations
- `GET /api/recommendation` - Get diet recommendation

### Meals
- `POST /api/meal/log` - Log a meal
- `GET /api/meals/today` - Get today's meals
- `GET /api/meals/history` - Get meal history
- `GET /api/meals/weekly-summary` - Get weekly summary

## Diet Recommendations

### Based on BMI
- **Underweight (< 18.5):** Weight gain diet with calorie surplus
- **Normal (18.5-24.9):** Maintenance diet with balanced nutrition
- **Overweight (25-29.9):** Weight loss diet with calorie deficit
- **Obese (30+):** Medical-grade diet plan

### Based on Dietary Preference
- **Vegetarian:** Plant-based proteins (lentils, chickpeas, tofu, paneer)
- **Non-Vegetarian:** Animal proteins (chicken, fish, eggs, lean meat)

### Calorie Targets
- Weight Loss: Base calories × 0.8
- Weight Gain: Base calories × 1.2
- Maintenance: Base calories

## Customization

### Add New Foods
Edit `diet_database.py` or modify `diet_plans.json` to add new food items.

### Change Colors
Modify CSS variables in `static/css/style.css`:
```css
:root {
    --primary-color: #10b981;
    --secondary-color: #3b82f6;
    /* ... other colors ... */
}
```

### Update Recommendations
Edit `diet_calculator.py` to change recommendation logic.

## Database

The application uses JSON files for storage by default:
- `data/users_db.json` - User profiles
- `data/meals_db.json` - Meal logs

### Switch to SQLite
In `config.py`, change:
```python
DATABASE_TYPE = "sqlite"
```

## Troubleshooting

### Port Already in Use
Change the port in `app.py`:
```python
app.run(debug=True, host='localhost', port=5001)
```

### Database Errors
Delete `data/` folder and restart - new databases will be created.

### Login Issues
Clear browser cookies and reload the page.

## Features To Add

- [ ] User authentication with password
- [ ] Email notifications for daily summaries
- [ ] Mobile app version
- [ ] Exercise tracking
- [ ] Recipe suggestions from external APIs
- [ ] Social sharing features
- [ ] Advanced analytics and graphs

## Contributing

Feel free to fork this project and submit pull requests for any improvements.

## License

This project is open source and available for personal and educational use.

## Support

For issues or questions, please open an issue in the project repository.

---

**Made with ❤️ for a healthier you!**
This Chatbot will help you make your daily Diet , Helps the user to maintain there diet and guide them accordingly.
