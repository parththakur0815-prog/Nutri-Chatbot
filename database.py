"""
Database management for Nutri-Chatbot
"""

import json
import sqlite3
import os
from config import DATABASE_TYPE, SQLITE_DB_PATH, JSON_USERS_PATH
from logs import setup_logger

logger = setup_logger(__name__)


class Database:
    """Database abstraction layer"""
    
    def __init__(self, db_type=DATABASE_TYPE):
        self.db_type = db_type
        
        if db_type == "sqlite":
            self.init_sqlite()
        elif db_type == "json":
            self.init_json()
    
    def init_sqlite(self):
        """Initialize SQLite database"""
        try:
            conn = sqlite3.connect(SQLITE_DB_PATH)
            cursor = conn.cursor()
            
            # Create users table
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS users (
                    user_id TEXT PRIMARY KEY,
                    name TEXT NOT NULL,
                    age INTEGER,
                    height REAL,
                    weight REAL,
                    gender TEXT,
                    dietary_preference TEXT,
                    created_date TIMESTAMP,
                    last_updated TIMESTAMP
                )
            """)
            
            # Create meals table
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS meals (
                    meal_id INTEGER PRIMARY KEY AUTOINCREMENT,
                    user_id TEXT NOT NULL,
                    meal_name TEXT,
                    calories REAL,
                    meal_type TEXT,
                    meal_date DATE,
                    meal_time TIME,
                    FOREIGN KEY (user_id) REFERENCES users(user_id)
                )
            """)
            
            conn.commit()
            conn.close()
            logger.info("SQLite database initialized successfully")
        except Exception as e:
            logger.error(f"Error initializing SQLite: {str(e)}")
    
    def init_json(self):
        """Initialize JSON database files"""
        try:
            if not os.path.exists(JSON_USERS_PATH):
                with open(JSON_USERS_PATH, 'w') as f:
                    json.dump({}, f)
                logger.info(f"Created JSON users file: {JSON_USERS_PATH}")
        except Exception as e:
            logger.error(f"Error initializing JSON: {str(e)}")
    
    def save_user(self, user_profile):
        """Save user profile to database"""
        try:
            if self.db_type == "json":
                users = self._read_json_users()
                users[user_profile.user_id] = user_profile.get_profile_summary()
                self._write_json_users(users)
                logger.info(f"User saved: {user_profile.name}")
            elif self.db_type == "sqlite":
                self._save_user_sqlite(user_profile)
        except Exception as e:
            logger.error(f"Error saving user: {str(e)}")
    
    def _save_user_sqlite(self, user_profile):
        """Save user to SQLite database"""
        try:
            conn = sqlite3.connect(SQLITE_DB_PATH)
            cursor = conn.cursor()
            
            cursor.execute("""
                INSERT OR REPLACE INTO users 
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
            """, (
                user_profile.user_id,
                user_profile.name,
                user_profile.age,
                user_profile.height,
                user_profile.weight,
                user_profile.gender,
                user_profile.dietary_preference,
                str(user_profile.created_date),
                str(user_profile.last_updated)
            ))
            
            conn.commit()
            conn.close()
        except Exception as e:
            logger.error(f"Error saving user to SQLite: {str(e)}")
    
    def _read_json_users(self):
        """Read users from JSON file"""
        try:
            with open(JSON_USERS_PATH, 'r') as f:
                return json.load(f)
        except:
            return {}
    
    def _write_json_users(self, users):
        """Write users to JSON file"""
        with open(JSON_USERS_PATH, 'w') as f:
            json.dump(users, f, indent=2)
    
    def get_user(self, user_id):
        """Retrieve user profile from database"""
        try:
            if self.db_type == "json":
                users = self._read_json_users()
                return users.get(user_id)
            elif self.db_type == "sqlite":
                return self._get_user_sqlite(user_id)
        except Exception as e:
            logger.error(f"Error retrieving user: {str(e)}")
        return None
    
    def _get_user_sqlite(self, user_id):
        """Get user from SQLite database"""
        try:
            conn = sqlite3.connect(SQLITE_DB_PATH)
            cursor = conn.cursor()
            
            cursor.execute("SELECT * FROM users WHERE user_id = ?", (user_id,))
            result = cursor.fetchone()
            conn.close()
            
            return result
        except Exception as e:
            logger.error(f"Error getting user from SQLite: {str(e)}")
            return None
