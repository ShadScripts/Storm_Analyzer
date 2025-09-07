import pandas as pd
import matplotlib.pyplot as plt
import sqlite3
import csv
import os


def get_path(path):
    return os.path.join(os.path.dirname(__file__), '..', path) # Function that finds path to a file

def create_database():
    conn = sqlite3.connect(get_path('weather.db'))
    cursor = conn.cursor() # Needed to move through data

    # Sets up sql table
    CREATE_TABLE_SQL = """ 
    CREATE TABLE IF NOT EXISTS weather_events (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        date TEXT NOT NULL,
        precipitation REAL,
        temp_max REAL,
        temp_min REAL,
        wind REAL,
        weather TEXT
    );
    """
    cursor.execute(CREATE_TABLE_SQL) 
    print("Table created successfully.")

    # Import data from csv
    with open(get_path('data/seattle-weather.csv'), 'r', encoding='utf-8') as csvfile: # Get path, open, read, assign
        csv_reader = csv.DictReader(csvfile)
        insert_sql = """
            INSERT INTO weather_events (date, precipitation, temp_max, temp_min, wind, weather)
            VALUES (?, ?, ?, ?, ?, ?)
        """
        for row in csv_reader:
            cursor.execute(insert_sql, (
                row['date'],
                float(row['precipitation']),
                float(row['temp_max']),
                float(row['temp_min']),
                float(row['wind']),
                row['weather']
            ))

    conn.commit()
    conn.close()
    print("Data imported successfully into 'weather_events' table!")

def get_connection():
    return sqlite3.connect(get_path('weather.db')) # Creates and returns a connection to SQLite db
print('done!')