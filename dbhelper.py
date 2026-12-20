import mysql.connector
import os
from dotenv import load_dotenv

load_dotenv()


class DB:

    def __init__(self):

        try:
            self.conn = mysql.connector.connect(
                host=os.getenv("DB_HOST"),
                user=os.getenv("DB_USER"),
                password=os.getenv("DB_PASSWORD"),
                database=os.getenv("DB_NAME"),
                port=int(os.getenv("DB_PORT"))
            )

            self.mycursor = self.conn.cursor()
            print("Connection established")

        except mysql.connector.Error as e:
            raise RuntimeError(f"Database connection failed: {e}")

    def fetch_city_names(self):

        self.mycursor.execute("""
            SELECT Source AS city FROM flights
            UNION
            SELECT Destination AS city FROM flights
            ORDER BY city;
        """)

        data = self.mycursor.fetchall()

        return [item[0] for item in data]

    def fetch_all_flights(self, source, destination):

        self.mycursor.execute("""
            SELECT Airline, Route, Dep_Time,
                   Duration, Total_Stops, Price
            FROM flights
            WHERE Source = %s AND Destination = %s
            ORDER BY Price ASC
        """, (source, destination))

        return self.mycursor.fetchall()

    def fetch_airline_frequency(self):

        self.mycursor.execute("""
            SELECT Airline, COUNT(*)
            FROM flights
            GROUP BY Airline
            ORDER BY COUNT(*) DESC
        """)

        data = self.mycursor.fetchall()

        airline = []
        frequency = []

        for item in data:
            airline.append(item[0])
            frequency.append(item[1])

        return airline, frequency

    def busy_airport(self):

        self.mycursor.execute("""
            SELECT airport, COUNT(*) AS frequency
            FROM (
                SELECT Source AS airport FROM flights
                UNION ALL
                SELECT Destination AS airport FROM flights
            ) AS airports
            GROUP BY airport
            ORDER BY frequency DESC
        """)

        data = self.mycursor.fetchall()

        city = []
        frequency = []

        for item in data:
            city.append(item[0])
            frequency.append(item[1])

        return city, frequency

    def daily_frequency(self):

        self.mycursor.execute("""
            SELECT Date_of_Journey, COUNT(*)
            FROM flights
            GROUP BY Date_of_Journey
            ORDER BY Date_of_Journey
        """)

        data = self.mycursor.fetchall()

        date = []
        frequency = []

        for item in data:
            date.append(item[0])
            frequency.append(item[1])

        return date, frequency

    def fetch_summary(self):

        self.mycursor.execute("""
            SELECT
                COUNT(*),
                COUNT(DISTINCT Airline),
                COUNT(DISTINCT CONCAT(Source, '-', Destination)),
                ROUND(AVG(Price), 2)
            FROM flights
        """)

        return self.mycursor.fetchone()

    def airline_average_price(self):

        self.mycursor.execute("""
            SELECT Airline, ROUND(AVG(Price), 2)
            FROM flights
            GROUP BY Airline
            ORDER BY AVG(Price) DESC
        """)

        return self.mycursor.fetchall()

    def monthly_frequency(self):

        self.mycursor.execute("""
            SELECT
                DATE_FORMAT(Date_of_Journey, '%Y-%m-01') AS month,
                COUNT(*) AS frequency
            FROM flights
            WHERE Date_of_Journey IS NOT NULL
            GROUP BY DATE_FORMAT(Date_of_Journey, '%Y-%m-01')
            ORDER BY month
        """)

        return self.mycursor.fetchall()


    def close(self):

        if self.conn.is_connected():
            self.mycursor.close()
            self.conn.close()