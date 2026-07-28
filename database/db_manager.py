import os
import sqlite3
from utilities.config_reader import ConfigReader
from utilities.logger_utility import LoggerUtility

logger = LoggerUtility.get_logger(__name__)

class DBManager:
    @staticmethod
    def get_connection():
        current_dir = os.path.dirname(os.path.abspath(__file__))
        # Resolve DB path relative to database dir
        db_file = os.path.join(current_dir, "shoptest.db")
        
        # Ensure directory exists
        os.makedirs(os.path.dirname(db_file), exist_ok=True)
        
        conn = sqlite3.connect(db_file)
        # Enable Foreign Key support in SQLite
        conn.execute("PRAGMA foreign_keys = ON;")
        return conn

    @classmethod
    def initialize_database(cls):
        """
        Creates tables (users, products, orders) and seeds mock data.
        """
        logger.info("Initializing shoptest database schema")
        conn = cls.get_connection()
        cursor = conn.cursor()

        try:
            # 1. Drop existing tables to start fresh
            cursor.execute("DROP TABLE IF EXISTS orders;")
            cursor.execute("DROP TABLE IF EXISTS products;")
            cursor.execute("DROP TABLE IF EXISTS users;")

            # 2. Create users table
            cursor.execute("""
                CREATE TABLE users (
                    user_id INTEGER PRIMARY KEY AUTOINCREMENT,
                    username TEXT NOT NULL UNIQUE,
                    password TEXT NOT NULL,
                    role TEXT NOT NULL DEFAULT 'customer'
                );
            """)

            # 3. Create products table
            cursor.execute("""
                CREATE TABLE products (
                    product_id INTEGER PRIMARY KEY AUTOINCREMENT,
                    product_name TEXT NOT NULL UNIQUE,
                    price REAL NOT NULL CHECK(price >= 0),
                    stock INTEGER NOT NULL CHECK(stock >= 0)
                );
            """)

            # 4. Create orders table with FK referencing users
            cursor.execute("""
                CREATE TABLE orders (
                    order_id INTEGER PRIMARY KEY AUTOINCREMENT,
                    user_id INTEGER NOT NULL,
                    order_date TEXT DEFAULT CURRENT_TIMESTAMP,
                    total_amount REAL NOT NULL CHECK(total_amount >= 0),
                    FOREIGN KEY(user_id) REFERENCES users(user_id)
                );
            """)

            logger.info("Tables created successfully. Seeding mock records...")

            # 5. Seed Users
            users_data = [
                ("standard_user", "secret_sauce", "customer"),
                ("locked_out_user", "secret_sauce", "customer"),
                ("problem_user", "secret_sauce", "customer"),
                ("admin_user", "admin123", "administrator")
            ]
            cursor.executemany("INSERT INTO users (username, password, role) VALUES (?, ?, ?);", users_data)

            # 6. Seed Products
            products_data = [
                ("Sauce Labs Backpack", 29.99, 10),
                ("Sauce Labs Bike Light", 9.99, 15),
                ("Sauce Labs Bolt T-Shirt", 15.99, 5),
                ("Sauce Labs Fleece Jacket", 49.99, 8)
            ]
            cursor.executemany("INSERT INTO products (product_name, price, stock) VALUES (?, ?, ?);", products_data)

            # 7. Seed Orders
            orders_data = [
                (1, 45.98), # User 1 (standard_user) spent $45.98
                (3, 15.99)  # User 3 (problem_user) spent $15.99
            ]
            cursor.executemany("INSERT INTO orders (user_id, total_amount) VALUES (?, ?);", orders_data)

            conn.commit()
            logger.info("Database initialized and seeded successfully!")

        except Exception as e:
            conn.rollback()
            logger.error(f"Failed to initialize database: {str(e)}")
            raise e
        finally:
            conn.close()

if __name__ == "__main__":
    DBManager.initialize_database()
