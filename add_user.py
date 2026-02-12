from werkzeug.security import generate_password_hash
import mysql.connector

# Function to connect to the database
def get_db_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",  # Change to your MySQL username
        password="",  # Change to your MySQL password
        database="db_ekskul_alif"  # Name of your database
    )

# Function to add a new user
def add_user(username, password, role, nama):
    # Hash the password
    hashed_password = generate_password_hash(password)

    # Connect to the database
    conn = get_db_connection()
    cursor = conn.cursor()

    # SQL query to insert the new user into the database
    query = """
        INSERT INTO tbl_user_alif (username_alif, password_alif, role_alif, nama_alif)
        VALUES (%s, %s, %s, %s)
    """
    cursor.execute(query, (username, hashed_password, role, nama))

    # Commit the transaction and close the connection
    conn.commit()
    cursor.close()
    conn.close()

    print(f"User '{username}' added successfully.")

# Main function to prompt the user for details
if __name__ == "__main__":
    print("Add a new user:")

    # Get user inputs
    username = input("Enter username: ")
    password = input("Enter password: ")
    role = input("Enter role (admin/siswa): ")
    nama = input("Enter name: ")

    # Add the user
    add_user(username, password, role, nama)
