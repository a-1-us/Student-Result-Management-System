import mysql.connector
def get_database_connection():
    conn = mysql.connector.connect(
        host="localhost", 
        user="root",
        password="78963",
        database="StudentResultDB"
    )
    return conn

try:
    conn = get_database_connection()
    print("Database connected successfully!")
    conn.close()
except mysql.connector.Error as err:
    print(f"Error: {err}")