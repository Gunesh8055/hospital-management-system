import os
import mysql.connector
from mysql.connector import Error
from dotenv import load_dotenv

load_dotenv()


def get_db_connection():
    try:
        connection = mysql.connector.connect(
            host=os.getenv("DB_HOST", "127.0.0.1"),
            port=int(os.getenv("DB_PORT", "3306")),
            user=os.getenv("MYSQL_USER"),
            password=os.getenv("MYSQL_PASSWORD"),
            database=os.getenv("MYSQL_DATABASE")
        )
        return connection

    except Error as error:
        print(f"Database connection error: {error}")
        return None


def create_tables():
    connection = get_db_connection()

    if connection is None:
        return

    cursor = connection.cursor()

    try:
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS Patients (
                Patient_ID INT AUTO_INCREMENT PRIMARY KEY,
                Name VARCHAR(100) NOT NULL,
                Age INT,
                Gender VARCHAR(10),
                Phone VARCHAR(15)
            )
        """)

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS Doctors (
                Doctor_ID INT AUTO_INCREMENT PRIMARY KEY,
                Name VARCHAR(100) NOT NULL,
                Specialization VARCHAR(100),
                Phone VARCHAR(15)
            )
        """)

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS Appointments (
                Appointment_ID INT AUTO_INCREMENT PRIMARY KEY,
                Patient_ID INT NOT NULL,
                Doctor_ID INT NOT NULL,
                Date DATE NOT NULL,
                Status VARCHAR(20) DEFAULT 'Booked',
                FOREIGN KEY (Patient_ID)
                    REFERENCES Patients(Patient_ID),
                FOREIGN KEY (Doctor_ID)
                    REFERENCES Doctors(Doctor_ID)
            )
        """)

        connection.commit()
        print("All three HMS tables created successfully!")

    except Error as error:
        print(f"Table creation error: {error}")

    finally:
        cursor.close()
        connection.close()


if __name__ == "__main__":
    create_tables()