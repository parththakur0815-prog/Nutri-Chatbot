# Quick Start Guide - Nutri-Chatbot

## Installation (5 minutes)

### Step 1: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 2: Run the Application
```bash
python app.py
```

### Step 3: Open in Browser
Navigate to: **http://localhost:5000**

---

## What to Expect

### First Time
1. Land on home page with registration form
2. Fill in your details (name, age, height, weight, gender, diet preference)
3. Create profile
4. Get redirected to dashboard

### Dashboard View
- Your profile summary
- Today's nutrition intake
- Quick action buttons
- Weekly calorie trends
- Recent meals logged

### Main Features

#### 1. Profile Page
- View your complete profile
- Update weight, height, age
- See health metrics (BMI, daily calories)
- Understand BMI categories

#### 2. Recommendations Page
- Get personalized diet plan
- Based on your BMI
- Specific to your diet preference (Veg/Non-Veg)
- Recommended foods list
- Daily calorie targets
- Nutrition tips

#### 3. Tracker Page
- Log meals throughout the day
- Enter meal name, type, and calories
- View today's summary
- See weekly statistics
- Access full meal history

#### 4. Dashboard
- Overview of everything
- Today's nutrition summary
- Weekly trends
- Quick access to all features

---

## Diet Recommendations Explained

### Based on Height & Weight (BMI)

**Underweight (BMI < 18.5)**
- Goal: Gain weight
- Approach: High-calorie, nutrient-dense foods
- Daily Calories: Base × 1.2

**Normal Weight (BMI 18.5-24.9)**
- Goal: Maintain weight
- Approach: Balanced, healthy diet
- Daily Calories: Base calories

**Overweight (BMI 25-29.9)**
- Goal: Lose weight
- Approach: Low-calorie, high-protein foods
- Daily Calories: Base × 0.8

**Obese (BMI > 30)**
- Goal: Lose weight
- Approach: Structured diet plan
- Daily Calories: Base × 0.8

### Based on Diet Preference

**Vegetarian**
- Proteins: Lentils, chickpeas, tofu, paneer, nuts
- Grains: Brown rice, whole wheat, oats
- Vegetables: All types encouraged
- Dairy: Milk, yogurt, cheese

**Non-Vegetarian**
- Proteins: Chicken, fish, eggs, lean beef
- Grains: Brown rice, whole wheat, oats
- Vegetables: All types encouraged
- Dairy: Milk, yogurt, cheese

---

## File Structure Overview

```
Nutri-Chatbot/
├── app.py                    ← Start here (Main Flask app)
├── templates/                ← HTML pages
│   ├── index.html           ← Home page
│   ├── dashboard.html       ← Main dashboard
│   ├── profile.html         ← Profile management
│   ├── tracker.html         ← Meal tracking
│   └── recommendations.html ← Diet recommendations
├── static/
│   ├── css/style.css        ← Beautiful styling
│   ├── js/api.js            ← API calls
│   └── js/main.js           ← UI logic
├── data/                    ← User data stored here
├── logs/                    ← Application logs
└── [Other Python files]
```

---

## Keyboard Shortcuts & Tips

- **Ctrl+R** - Refresh dashboard
- **Tab** - Navigate between form fields
- Use **Tab** to navigate the website
- All data is saved automatically

---

## Common Issues & Solutions

### Issue: "Port 5000 already in use"
**Solution:** 
- Close other applications using port 5000, OR
- Change port in `app.py` line: `app.run(port=5001)`

### Issue: "Module not found"
**Solution:**
```bash
pip install --upgrade -r requirements.txt
```

### Issue: "Data not saving"
**Solution:**
- Check if `data/` folder exists
- Ensure write permissions for the folder
- Restart the application

### Issue: "Profile not loading"
**Solution:**
- Clear browser cookies
- Logout and login again
- Refresh the page (Ctrl+R)

---

## Feature Walkthrough

### Step 1: Register
1. Go to http://localhost:5000
2. Fill in registration form
3. Click "Create Profile & Get Started"

### Step 2: View Dashboard
- See your profile
- Check today's stats
- Click buttons for other features

### Step 3: Get Recommendations
- Go to Recommendations page
- See your personalized diet plan
- Read the foods you should eat

### Step 4: Log Meals
- Go to Tracker page
- Enter meal details
- Watch your daily calories update

### Step 5: Monitor Progress
- Check dashboard regularly
- View weekly summaries
- Update profile as needed

---

## Data Storage

### Where is my data saved?
- User profiles: `data/users_db.json`
- Meal logs: `data/meals_db.json`
- Application logs: `logs/app.log`

### Can I delete my data?
Yes! Delete the `data/` folder and restart. Fresh databases will be created.

---

## Customization Tips

### Change app name
Edit `templates/index.html` and search for "Nutri-Chatbot"

### Change colors
Edit `static/css/style.css` - search for `--primary-color`

### Change recommended foods
Edit `diet_plans.json` or `diet_database.py`

---

## Next Steps

1. ✅ Install requirements
2. ✅ Run `python app.py`
3. ✅ Create your profile
4. ✅ Get diet recommendations
5. ✅ Start logging meals!

---

## Support

If you encounter any issues:
1. Check the logs in `logs/app.log`
2. Review this Quick Start Guide
3. Check the main README.md

**Happy tracking! 🍎**
