import mysql.connector

def create_connection():
    """
    Creates and returns a MySQL database connection.
    If connection fails, returns None.
    """
    try:
        conn = mysql.connector.connect(
            host="localhost",
            user="root",
            password="2052",
            database="taskmanager"
        )
        return conn

    except mysql.connector.Error as err:
        print("Database Error:", err)
        return None
