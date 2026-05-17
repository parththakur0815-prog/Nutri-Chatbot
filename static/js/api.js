/* ======================== API FUNCTIONS ======================== */

const API_BASE_URL = 'http://localhost:5000/api';

// ======================== AUTH FUNCTIONS ========================

async function registerUser() {
    const formData = {
        name: document.getElementById('name').value,
        age: document.getElementById('age').value,
        height: document.getElementById('height').value,
        weight: document.getElementById('weight').value,
        gender: document.getElementById('gender').value,
        dietary_pref: document.getElementById('dietary_pref').value
    };

    try {
        const response = await fetch(`${API_BASE_URL}/register`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            credentials: 'include',
            body: JSON.stringify(formData)
        });

        const data = await response.json();

        const messageElement = document.getElementById('registrationMessage');
        if (data.success) {
            showMessage(messageElement, data.message, 'success');
            setTimeout(() => {
                window.location.href = '/dashboard';
            }, 1500);
        } else {
            showMessage(messageElement, data.message, 'error');
        }
    } catch (error) {
        console.error('Registration error:', error);
        showMessage(document.getElementById('registrationMessage'), 'Registration failed. Please try again.', 'error');
    }
}

async function checkSession() {
    try {
        const response = await fetch(`${API_BASE_URL}/session/check`, {
            method: 'GET',
            credentials: 'include'
        });

        const data = await response.json();
        return data.logged_in;
    } catch (error) {
        console.error('Session check error:', error);
        return false;
    }
}

async function logout() {
    try {
        await fetch(`${API_BASE_URL}/session/logout`, {
            method: 'POST',
            credentials: 'include'
        });
        window.location.href = '/';
    } catch (error) {
        console.error('Logout error:', error);
    }
}

// ======================== PROFILE FUNCTIONS ========================

async function getProfile() {
    try {
        const response = await fetch(`${API_BASE_URL}/profile`, {
            method: 'GET',
            credentials: 'include'
        });

        const data = await response.json();
        return data.success ? data.profile : null;
    } catch (error) {
        console.error('Get profile error:', error);
        return null;
    }
}

async function updateProfile() {
    const height = document.getElementById('updateHeight').value;
    const weight = document.getElementById('updateWeight').value;
    const age = document.getElementById('updateAge').value;

    const updateData = {};
    if (height) updateData.height = height;
    if (weight) updateData.weight = weight;
    if (age) updateData.age = age;

    if (Object.keys(updateData).length === 0) {
        showMessage(document.getElementById('updateMessage'), 'Please fill in at least one field', 'info');
        return;
    }

    try {
        const response = await fetch(`${API_BASE_URL}/profile/update`, {
            method: 'PUT',
            headers: {
                'Content-Type': 'application/json'
            },
            credentials: 'include',
            body: JSON.stringify(updateData)
        });

        const data = await response.json();

        if (data.success) {
            showMessage(document.getElementById('updateMessage'), data.message, 'success');
            loadProfile();
        } else {
            showMessage(document.getElementById('updateMessage'), data.message, 'error');
        }
    } catch (error) {
        console.error('Update profile error:', error);
        showMessage(document.getElementById('updateMessage'), 'Failed to update profile', 'error');
    }
}

// ======================== RECOMMENDATION FUNCTIONS ========================

async function getRecommendation() {
    try {
        const response = await fetch(`${API_BASE_URL}/recommendation`, {
            method: 'GET',
            credentials: 'include'
        });

        const data = await response.json();
        return data.success ? data.recommendation : null;
    } catch (error) {
        console.error('Get recommendation error:', error);
        return null;
    }
}

// ======================== MEAL LOGGING FUNCTIONS ========================

async function logMeal() {
    const formData = {
        meal_name: document.getElementById('mealName').value,
        meal_type: document.getElementById('mealType').value,
        calories: document.getElementById('calories').value
    };

    try {
        const response = await fetch(`${API_BASE_URL}/meal/log`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            credentials: 'include',
            body: JSON.stringify(formData)
        });

        const data = await response.json();

        const messageElement = document.getElementById('logMessage');
        if (data.success) {
            showMessage(messageElement, data.message, 'success');
            document.getElementById('logMealForm').reset();
            loadTrackerData();
        } else {
            showMessage(messageElement, data.message, 'error');
        }
    } catch (error) {
        console.error('Log meal error:', error);
        showMessage(document.getElementById('logMessage'), 'Failed to log meal', 'error');
    }
}

async function getTodayMeals() {
    try {
        const response = await fetch(`${API_BASE_URL}/meals/today`, {
            method: 'GET',
            credentials: 'include'
        });

        const data = await response.json();
        return data.success ? data.summary : null;
    } catch (error) {
        console.error('Get today meals error:', error);
        return null;
    }
}

async function getMealHistory() {
    try {
        const response = await fetch(`${API_BASE_URL}/meals/history?days=7`, {
            method: 'GET',
            credentials: 'include'
        });

        const data = await response.json();
        return data.success ? data.history : null;
    } catch (error) {
        console.error('Get meal history error:', error);
        return null;
    }
}

async function getWeeklySummary() {
    try {
        const response = await fetch(`${API_BASE_URL}/meals/weekly-summary`, {
            method: 'GET',
            credentials: 'include'
        });

        const data = await response.json();
        return data.success ? {
            summary: data.weekly_summary,
            average: data.average_daily_calories
        } : null;
    } catch (error) {
        console.error('Get weekly summary error:', error);
        return null;
    }
}

// ======================== UTILITY FUNCTIONS ========================

function showMessage(element, message, type = 'info') {
    if (!element) return;
    
    element.textContent = message;
    element.className = `message show ${type}`;
    
    setTimeout(() => {
        element.className = 'message';
    }, 5000);
}

function formatDate(dateString) {
    const date = new Date(dateString);
    return date.toLocaleDateString('en-US', {
        year: 'numeric',
        month: 'short',
        day: 'numeric'
    });
}

function calculateBMI(weight, height) {
    const heightInMeters = height / 100;
    return (weight / (heightInMeters * heightInMeters)).toFixed(2);
}

function getBMICategory(bmi) {
    if (bmi < 18.5) return 'Underweight';
    if (bmi < 24.9) return 'Normal Weight';
    if (bmi < 29.9) return 'Overweight';
    return 'Obese';
}
