import pandas as pd
import mysql.connector
from dotenv import load_dotenv
import os

load_dotenv()

# Database connection
conn = mysql.connector.connect(
    host=os.getenv("DB_HOST"),
    user=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD"),
    database=os.getenv("DB_NAME"),
    port=int(os.getenv("DB_PORT"))
)

cursor = conn.cursor()

# Read CSV
df = pd.read_csv("data/flights.csv")

# Convert date
df["Date_of_Journey"] = pd.to_datetime(
    df["Date_of_Journey"],
    format="%d-%m-%Y",
    errors="coerce"
).dt.date

# Convert price
df["Price"] = pd.to_numeric(df["Price"], errors="coerce")

# Handle missing values
df = df.where(pd.notna(df), None)

# Clear old records
cursor.execute("DELETE FROM flights")

# Insert records
query = """
INSERT INTO flights (
    Airline, Date_of_Journey, Source, Destination,
    Route, Dep_Time, Duration, Total_Stops,
    Price, Flight_Availability
)
VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
"""

# Convert NaN and NaT into Python None (SQL NULL)
df = df.astype(object).where(pd.notna(df), None)

records = df.values.tolist()

cursor.executemany(query, records)

conn.commit()

# Verify records
cursor.execute("SELECT COUNT(*) FROM flights")
count = cursor.fetchone()[0]

print(f"Successfully loaded {count:,} records.")

cursor.close()
conn.close()