import pytest
import sqlite3
from database.db_manager import DBManager
from utilities.logger_utility import LoggerUtility

logger = LoggerUtility.get_logger(__name__)

@pytest.fixture(scope="module", autouse=True)
def setup_db():
    """
    Module level fixture that initializes/seeds the database once before testing starts.
    """
    logger.info("Setting up database for database test suite")
    DBManager.initialize_database()
    yield

@pytest.fixture(scope="function")
def db_conn():
    """
    Function-level fixture supplying a clean db connection and rolling back changes on exit.
    """
    conn = DBManager.get_connection()
    yield conn
    conn.rollback()
    conn.close()

@pytest.mark.database
def test_select_queries(db_conn):
    """
    Test: SELECT validation
    Verifies retrieval of seeded standard users and products.
    """
    logger.info("Executing test_select_queries")
    cursor = db_conn.cursor()
    
    # Verify standard users are present
    cursor.execute("SELECT username, role FROM users WHERE username = 'standard_user';")
    row = cursor.fetchone()
    assert row is not None, "Failed to retrieve standard_user"
    assert row[1] == "customer", f"Expected role 'customer', got {row[1]}"
    
    # Verify products are present
    cursor.execute("SELECT product_name, price FROM products WHERE price > 20;")
    rows = cursor.fetchall()
    assert len(rows) >= 2, "Expected at least 2 products costing more than $20"

@pytest.mark.database
def test_insert_query(db_conn):
    """
    Test: INSERT validation
    Inserts a new product and queries it back.
    """
    logger.info("Executing test_insert_query")
    cursor = db_conn.cursor()
    
    # Insert new product
    cursor.execute("INSERT INTO products (product_name, price, stock) VALUES ('Sauce Labs Red Hoodie', 59.99, 12);")
    
    # Select and verify insertion
    cursor.execute("SELECT price, stock FROM products WHERE product_name = 'Sauce Labs Red Hoodie';")
    row = cursor.fetchone()
    assert row is not None, "Product was not inserted"
    assert row[0] == 59.99, f"Price mismatch: {row[0]}"
    assert row[1] == 12, f"Stock mismatch: {row[1]}"

@pytest.mark.database
def test_update_query(db_conn):
    """
    Test: UPDATE validation
    Modifies a product's stock value and asserts modification.
    """
    logger.info("Executing test_update_query")
    cursor = db_conn.cursor()
    
    # Update stock of Backpack
    cursor.execute("UPDATE products SET stock = 18 WHERE product_name = 'Sauce Labs Backpack';")
    
    # Verify update
    cursor.execute("SELECT stock FROM products WHERE product_name = 'Sauce Labs Backpack';")
    row = cursor.fetchone()
    assert row[0] == 18, f"Expected updated stock of 18, got {row[0]}"

@pytest.mark.database
def test_delete_query(db_conn):
    """
    Test: DELETE validation
    Deletes an order record and verifies it no longer exists.
    """
    logger.info("Executing test_delete_query")
    cursor = db_conn.cursor()
    
    # Delete order with id = 2
    cursor.execute("DELETE FROM orders WHERE order_id = 2;")
    
    # Verify removal
    cursor.execute("SELECT * FROM orders WHERE order_id = 2;")
    row = cursor.fetchone()
    assert row is None, "Order with id=2 was not deleted"

@pytest.mark.database
def test_primary_key_constraint(db_conn):
    """
    Test: Primary Key constraint check
    Attempts to insert an order with an existing primary key ID (should raise sqlite3.IntegrityError).
    """
    logger.info("Executing test_primary_key_constraint")
    cursor = db_conn.cursor()
    
    # Try inserting user with user_id = 1 (already exists)
    with pytest.raises(sqlite3.IntegrityError) as exc_info:
        cursor.execute("INSERT INTO users (user_id, username, password) VALUES (1, 'another_user', 'pass');")
    
    logger.info(f"Integrity Error raised as expected: {exc_info.value}")
    assert "UNIQUE constraint failed" in str(exc_info.value) or "PRIMARY KEY" in str(exc_info.value)

@pytest.mark.database
def test_foreign_key_constraint(db_conn):
    """
    Test: Foreign Key constraint check
    Attempts to insert an order with a non-existent user_id (should fail).
    """
    logger.info("Executing test_foreign_key_constraint")
    cursor = db_conn.cursor()
    
    # Inserts order with user_id = 999 (does not exist)
    with pytest.raises(sqlite3.IntegrityError) as exc_info:
        cursor.execute("INSERT INTO orders (user_id, total_amount) VALUES (999, 100.0);")
        
    logger.info(f"Integrity Error raised as expected for Foreign Key check: {exc_info.value}")
    assert "FOREIGN KEY constraint failed" in str(exc_info.value)

@pytest.mark.database
def test_unique_constraint_duplicate_records(db_conn):
    """
    Test: Unique constraint duplicate validation
    Attempts to insert standard_user a second time (should fail).
    """
    logger.info("Executing test_unique_constraint_duplicate_records")
    cursor = db_conn.cursor()
    
    with pytest.raises(sqlite3.IntegrityError) as exc_info:
        cursor.execute("INSERT INTO users (username, password) VALUES ('standard_user', 'newpass');")
        
    logger.info(f"Integrity Error raised for duplicate username: {exc_info.value}")
    assert "UNIQUE constraint failed" in str(exc_info.value)

@pytest.mark.database
def test_null_value_constraint(db_conn):
    """
    Test: NULL constraint check
    Attempts to insert a user with a NULL username (should fail).
    """
    logger.info("Executing test_null_value_constraint")
    cursor = db_conn.cursor()
    
    with pytest.raises(sqlite3.IntegrityError) as exc_info:
        cursor.execute("INSERT INTO users (username, password) VALUES (NULL, 'pass');")
        
    logger.info(f"Integrity Error raised for NULL username: {exc_info.value}")
    assert "NOT NULL constraint failed" in str(exc_info.value)

@pytest.mark.database
def test_check_constraint_negative_values(db_conn):
    """
    Test: CHECK constraint check
    Attempts to insert a product with a negative price (should fail).
    """
    logger.info("Executing test_check_constraint_negative_values")
    cursor = db_conn.cursor()
    
    with pytest.raises(sqlite3.IntegrityError) as exc_info:
        cursor.execute("INSERT INTO products (product_name, price, stock) VALUES ('Discount Item', -5.0, 10);")
        
    logger.info(f"Integrity Error raised for negative price CHECK: {exc_info.value}")
    assert "CHECK constraint failed" in str(exc_info.value)
