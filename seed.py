#!/usr/bin/python3
import csv
import mysql.connector
import uuid


def connect_db():
    """Connects to MySQL server"""
    try:
        return mysql.connector.connect(
            host="localhost",
            user="root",
            password=""  # change if needed
        )
    except mysql.connector.Error:
        return None


def create_database(connection):
    """Creates database ALX_prodev"""
    cursor = connection.cursor()
    cursor.execute("CREATE DATABASE IF NOT EXISTS ALX_prodev")
    cursor.close()


def connect_to_prodev():
    """Connects to ALX_prodev database"""
    try:
        return mysql.connector.connect(
            host="localhost",
            user="root",
            password="",  # change if needed
            database="ALX_prodev"
        )
    except mysql.connector.Error:
        return None


def create_table(connection):
    """Creates user_data table"""
    cursor = connection.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS user_data (
            user_id CHAR(36) PRIMARY KEY,
            name VARCHAR(255) NOT NULL,
            email VARCHAR(255) NOT NULL,
            age DECIMAL(5,2) NOT NULL,
            INDEX(user_id)
        )
    """)
    connection.commit()
    cursor.close()
    print("Table user_data created successfully")


def insert_data(connection, csv_file):
    """Inserts CSV data into table"""
    cursor = connection.cursor()
    with open(csv_file, newline='') as file:
        reader = csv.DictReader(file)
        for row in reader:
            cursor.execute("""
                INSERT IGNORE INTO user_data (user_id, name, email, age)
                VALUES (%s, %s, %s, %s)
            """, (
                str(uuid.uuid4()),
                row['name'],
                row['email'],
                row['age']
            ))
    connection.commit()
    cursor.close()
