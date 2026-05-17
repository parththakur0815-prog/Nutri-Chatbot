/* ======================== MAIN UI FUNCTIONS ======================== */

// ======================== DASHBOARD FUNCTIONS ========================

async function loadDashboard() {
    try {
        // Load Profile
        const profile = await getProfile();
        if (profile) {
            displayProfileCard(profile);
            displayBMIStatus(profile);
        }

        // Load Today's Summary
        const todaySummary = await getTodayMeals();
        if (todaySummary) {
            displayTodaySummary(todaySummary);
        }

        // Load Weekly Data
        const weeklySummary = await getWeeklySummary();
        if (weeklySummary) {
            displayWeeklyChart(weeklySummary);
        }

        // Load Recent Meals
        const mealHistory = await getMealHistory();
        if (mealHistory) {
            displayRecentMeals(mealHistory);
        }
    } catch (error) {
        console.error('Dashboard load error:', error);
    }
}

function displayProfileCard(profile) {
    const container = document.getElementById('profileCard');
    if (!container) return;

    const bmi = calculateBMI(profile.weight, profile.height);
    const bmiCategory = getBMICategory(bmi);

    container.innerHTML = `
        <div class="profile-info">
            <p><strong>Name:</strong> ${profile.name}</p>
            <p><strong>Age:</strong> ${profile.age} years</p>
            <p><strong>Height:</strong> ${profile.height} cm</p>
            <p><strong>Weight:</strong> ${profile.weight} kg</p>
            <p><strong>Gender:</strong> ${profile.gender === 'M' ? 'Male' : profile.gender === 'F' ? 'Female' : 'Other'}</p>
            <p><strong>Diet Preference:</strong> ${profile.dietary_preference === 'veg' ? 'Vegetarian' : 'Non-Vegetarian'}</p>
        </div>
    `;
}

function displayBMIStatus(profile) {
    const container = document.getElementById('bmiStatus');
    if (!container) return;

    const bmi = calculateBMI(profile.weight, profile.height);
    const status = getBMICategory(bmi);

    let statusClass = 'normal';
    if (bmi < 18.5) statusClass = 'underweight';
    else if (bmi < 25) statusClass = 'normal';
    else if (bmi < 30) statusClass = 'overweight';
    else statusClass = 'obese';

    container.innerHTML = `
        <div class="bmi-display">
            <p><strong>BMI:</strong> ${bmi}</p>
            <p><strong>Status:</strong> <span style="color: var(--primary-color); font-weight: 600;">${status}</span></p>
        </div>
    `;
}

function displayTodaySummary(summary) {
    const container = document.getElementById('todaySummary');
    if (!container) return;

    container.innerHTML = `
        <div class="summary-display">
            <p><strong>Total Meals:</strong> ${summary.total_meals}</p>
            <p><strong>Total Calories:</strong> ${summary.total_calories} kcal</p>
            <p class="small">${summary.meals_detail}</p>
        </div>
    `;
}

function displayWeeklyChart(weeklySummary) {
    const container = document.getElementById('weeklyChart');
    if (!container) return;

    const summaryData = weeklySummary.summary || {};
    const average = weeklySummary.average || 0;

    let html = `<div class="weekly-summary-grid">`;
    
    Object.entries(summaryData).forEach(([date, data]) => {
        const dateObj = new Date(date);
        const dayName = dateObj.toLocaleDateString('en-US', { weekday: 'short' });
        
        html += `
            <div class="daily-stat">
                <div class="daily-date">${dayName}</div>
                <div class="daily-calories">${data.total_calories}</div>
                <small>${data.meals_count} meals</small>
            </div>
        `;
    });

    html += `</div>`;
    html += `<p style="margin-top: 1.5rem; text-align: center;"><strong>Average Daily Calories:</strong> ${Math.round(average)} kcal</p>`;

    container.innerHTML = html;
}

function displayRecentMeals(mealHistory) {
    const container = document.getElementById('recentMeals');
    if (!container) return;

    const allMeals = [];
    Object.entries(mealHistory).forEach(([date, meals]) => {
        meals.forEach(meal => {
            allMeals.push({
                date: date,
                ...meal
            });
        });
    });

    // Show only last 10 meals
    const recentMeals = allMeals.slice(-10).reverse();

    if (recentMeals.length === 0) {
        container.innerHTML = '<p>No meals logged yet.</p>';
        return;
    }

    let html = '';
    recentMeals.forEach(meal => {
        html += `
            <div class="meal-item">
                <strong>${meal.meal_name}</strong> (${meal.meal_type})<br>
                <small>${meal.calories} kcal • ${meal.time}</small>
            </div>
        `;
    });

    container.innerHTML = html;
}

// ======================== PROFILE PAGE FUNCTIONS ========================

async function loadProfile() {
    try {
        const profile = await getProfile();
        if (profile) {
            displayProfileInfo(profile);
            displayMetrics(profile);
        }
    } catch (error) {
        console.error('Profile load error:', error);
    }
}

function displayProfileInfo(profile) {
    const container = document.getElementById('profileInfo');
    if (!container) return;

    const bmi = calculateBMI(profile.weight, profile.height);

    container.innerHTML = `
        <div class="profile-info">
            <p><strong>Name:</strong> ${profile.name}</p>
            <p><strong>Age:</strong> ${profile.age} years</p>
            <p><strong>Height:</strong> ${profile.height} cm</p>
            <p><strong>Weight:</strong> ${profile.weight} kg</p>
            <p><strong>Gender:</strong> ${profile.gender === 'M' ? 'Male' : profile.gender === 'F' ? 'Female' : 'Other'}</p>
            <p><strong>BMI:</strong> ${bmi}</p>
            <p><strong>BMI Status:</strong> ${getBMICategory(bmi)}</p>
            <p><strong>Diet Preference:</strong> ${profile.dietary_preference === 'veg' ? 'Vegetarian' : 'Non-Vegetarian'}</p>
        </div>
    `;
}

function displayMetrics(profile) {
    const bmi = calculateBMI(profile.weight, profile.height);
    const baseCals = calculateBaseCalories(profile);

    document.getElementById('metricBMI').textContent = bmi;
    document.getElementById('metricStatus').textContent = getBMICategory(bmi);
    document.getElementById('metricCalories').textContent = baseCals;
    document.getElementById('metricDiet').textContent = profile.dietary_preference === 'veg' ? 'Vegetarian' : 'Non-Vegetarian';
}

function calculateBaseCalories(profile) {
    const weight = profile.weight;
    const height = profile.height;
    const age = profile.age;
    const gender = profile.gender;

    let bmr;
    if (gender === 'M') {
        bmr = 10 * weight + 6.25 * height - 5 * age + 5;
    } else {
        bmr = 10 * weight + 6.25 * height - 5 * age - 161;
    }

    return Math.round(bmr * 1.55);
}

// ======================== TRACKER PAGE FUNCTIONS ========================

async function loadTrackerData() {
    try {
        // Load Today's Summary
        const todaySummary = await getTodayMeals();
        if (todaySummary) {
            displayTrackerSummary(todaySummary);
            displayMealsList(todaySummary);
        }

        // Load Weekly Summary
        const weeklySummary = await getWeeklySummary();
        if (weeklySummary) {
            displayWeeklySummaryData(weeklySummary);
        }

        // Load Meal History
        const mealHistory = await getMealHistory();
        if (mealHistory) {
            displayMealHistory(mealHistory);
        }
    } catch (error) {
        console.error('Tracker load error:', error);
    }
}

function displayTrackerSummary(summary) {
    const container = document.getElementById('todayTrackerSummary');
    if (!container) return;

    container.innerHTML = `
        <div class="summary-box">
            <p><strong>Total Meals Logged:</strong> ${summary.total_meals}</p>
            <p><strong>Total Calories:</strong> ${summary.total_calories} kcal</p>
        </div>
    `;
}

function displayMealsList(summary) {
    const container = document.getElementById('todayMealsList');
    if (!container) return;

    if (summary.meals_detail === 'No meals logged today.') {
        container.innerHTML = '<p>No meals logged yet today. Start logging your meals!</p>';
        return;
    }

    const mealsHTML = summary.meals_detail
        .split('\n')
        .filter(line => line.trim().startsWith('•'))
        .map(line => `<div class="meal-item">${line.trim().substring(2)}</div>`)
        .join('');

    container.innerHTML = mealsHTML;
}

function displayWeeklySummaryData(weeklySummary) {
    const container = document.getElementById('weeklySummary');
    if (!container) return;

    const summaryData = weeklySummary.summary || {};

    let html = '';
    Object.entries(summaryData).forEach(([date, data]) => {
        const dateObj = new Date(date);
        const formattedDate = dateObj.toLocaleDateString('en-US', { 
            month: 'short', 
            day: 'numeric' 
        });

        html += `
            <div class="daily-stat">
                <div class="daily-date">${formattedDate}</div>
                <div class="daily-calories">${data.total_calories}</div>
                <small>${data.meals_count} meals</small>
            </div>
        `;
    });

    container.innerHTML = html;
}

function displayMealHistory(mealHistory) {
    const container = document.getElementById('mealHistory');
    if (!container) return;

    if (Object.keys(mealHistory).length === 0) {
        container.innerHTML = '<p>No meal history available.</p>';
        return;
    }

    let html = '';
    Object.entries(mealHistory).sort().reverse().forEach(([date, meals]) => {
        const dateObj = new Date(date);
        const formattedDate = dateObj.toLocaleDateString('en-US', {
            weekday: 'long',
            year: 'numeric',
            month: 'long',
            day: 'numeric'
        });

        html += `<h4>${formattedDate}</h4>`;

        meals.forEach(meal => {
            html += `
                <div class="meal-history-item">
                    <strong>${meal.meal_name}</strong> (${meal.meal_type})<br>
                    <small>${meal.calories} kcal at ${meal.time}</small>
                </div>
            `;
        });
    });

    container.innerHTML = html;
}

// ======================== RECOMMENDATIONS PAGE FUNCTIONS ========================

async function loadRecommendations() {
    try {
        const profile = await getProfile();
        const recommendation = await getRecommendation();

        if (profile && recommendation) {
            displayRecommendationCard(profile, recommendation);
        }
    } catch (error) {
        console.error('Recommendations load error:', error);
    }
}

function displayRecommendationCard(profile, rec) {
    const container = document.getElementById('recommendationContainer');
    if (!container) return;

    const bmi = calculateBMI(profile.weight, profile.height);
    const baseCals = calculateBaseCalories(profile);

    let goalCalories = baseCals;
    if (rec.goal.includes('LOSE')) {
        goalCalories = Math.round(baseCals * 0.8);
    } else if (rec.goal.includes('GAIN')) {
        goalCalories = Math.round(baseCals * 1.2);
    }

    const foodsArray = rec.suggested_foods
        .split('Recommended Foods:')[1]
        .split('Tips:')[0]
        .trim()
        .split('\n')
        .filter(f => f.trim().startsWith('•'))
        .map(f => `<li>${f.trim().substring(2)}</li>`)
        .join('');

    container.innerHTML = `
        <div class="card recommendation-card">
            <h3>Your Personalized Diet Recommendation</h3>
            
            <div class="rec-header">
                <div class="rec-stats">
                    <div class="rec-stat">
                        <span class="rec-label">BMI</span>
                        <span class="rec-value">${bmi}</span>
                    </div>
                    <div class="rec-stat">
                        <span class="rec-label">Status</span>
                        <span class="rec-value">${rec.status}</span>
                    </div>
                </div>
                <div class="rec-stats">
                    <div class="rec-stat">
                        <span class="rec-label">Goal</span>
                        <span class="rec-value">${rec.goal.replace(/_/g, ' ')}</span>
                    </div>
                    <div class="rec-stat">
                        <span class="rec-label">Diet Type</span>
                        <span class="rec-value">${rec.diet_type}</span>
                    </div>
                </div>
            </div>

            <div class="rec-stat">
                <span class="rec-label">Daily Calorie Target</span>
                <span class="rec-value">${goalCalories} kcal</span>
            </div>

            <div style="margin-top: 2rem;">
                <h4>Recommended Foods:</h4>
                <ul class="benefits-list">
                    ${foodsArray}
                </ul>
            </div>

            <div style="margin-top: 1.5rem; padding: 1.5rem; background: var(--light-color); border-radius: 8px;">
                <h4>Recommendations:</h4>
                <ul class="benefits-list">
                    <li>💧 Drink at least 8-10 glasses of water daily</li>
                    <li>🏃 Exercise regularly for best results</li>
                    <li>🕐 Maintain consistent meal times</li>
                    <li>📊 Track your progress weekly</li>
                    <li>🥗 Include variety in your diet</li>
                </ul>
            </div>
        </div>
    `;
}

// ======================== INITIALIZATION ========================

document.addEventListener('DOMContentLoaded', async () => {
    // Check authentication for protected pages
    const currentPage = window.location.pathname;
    
    if (currentPage !== '/' && currentPage !== '' && !currentPage.includes('index')) {
        if (!await checkSession()) {
            window.location.href = '/';
        }
    }
});
