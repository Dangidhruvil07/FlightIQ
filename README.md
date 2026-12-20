# ✈️ FlightIQ – Flight Data Analysis Dashboard

FlightIQ is a flight data analysis project built using Python, Pandas, MySQL, Streamlit, and Plotly.

The project allows users to explore flight information, compare flight prices, understand airline patterns, and analyze flight trends through an interactive dashboard.

## 1. What I Built

I built FlightIQ to analyze flight data and present useful information through an interactive dashboard.

The dashboard includes:

- **Overview:** Displays total flight records, number of airlines, unique routes, and average flight price.
- **Check Flights:** Allows users to select a source and destination to view available records and compare flight prices.
- **Analytics:** Shows airline frequency, average prices, city frequency, and monthly flight trends.
- **About:** Provides information about the project and technologies used.

The project uses a static dataset stored in a MySQL database. It does not provide live flight schedules or real-time ticket availability.

## 2. Why I Built This Project

I built FlightIQ to apply my Python, Pandas, SQL, and data visualization knowledge to a practical project.

While learning data analysis, I wanted to move beyond working only with CSV files and notebooks.

I wanted to understand how different technologies work together in a complete data analysis application.

Through this project, I practised:

- Working with structured datasets.
- Storing and retrieving data using MySQL.
- Writing SQL queries for data analysis.
- Connecting Python applications with databases.
- Creating interactive dashboards.
- Presenting analytical results through visualizations.

## 3. How the Project Works (Logic)

**CSV Dataset → Python & Pandas → MySQL Database → SQL Queries → Streamlit Dashboard → Plotly Visualizations**

### Step 1: Data Loading

I used Pandas to read the flight dataset from a CSV file.

The data was prepared before inserting it into MySQL. Missing values were handled, and the data was converted into suitable formats.

### Step 2: Database Storage

I created a MySQL database to store the flight records.

The Python application connects to MySQL using `mysql.connector`.

### Step 3: Data Retrieval and Analysis

I wrote SQL queries to retrieve and analyze information.

Some examples:

- Counting total flight records.
- Finding the number of unique airlines.
- Calculating average flight prices.
- Comparing prices between selected routes.
- Counting flight records by airline and city.
- Grouping flight records by month.

### Step 4: Dashboard and Visualization

Streamlit is used to create the dashboard interface.

The retrieved data is displayed using Plotly charts, tables, and summary metrics.

Users can interact with the dashboard by selecting routes and exploring different analytical sections.

## 4. Technologies Used and Why

| Technology | Why I Used It |
|---|---|
| Python | Main programming language for the project. |
| Pandas | Reading, cleaning, and preparing flight data. |
| MySQL | Storing structured flight records and managing data. |
| SQL | Filtering, grouping, aggregating, and analyzing records. |
| mysql.connector | Connecting Python with the MySQL database. |
| Streamlit | Building an interactive dashboard using Python. |
| Plotly | Creating interactive charts and visualizations. |

## 5. Key Learnings

While building FlightIQ, I learned how to:

- Connect a Python application to a MySQL database.
- Clean and prepare data before database insertion.
- Write SQL queries for analytical purposes.
- Handle missing values during data loading.
- Use Python to retrieve database records.
- Build an interactive dashboard with Streamlit.
- Create charts using Plotly.
- Organize a project into separate Python files.

## 6. Project Structure

```text
FlightIQ/
│
├── app.py
├── dbhelper.py
├── loaddata.py
├── requirements.txt
├── .gitignore
│
├── data/
│   └── flights.csv
│
└── database/
    └── schema.sql
```

## 7. Project Limitations

- The project uses a static flight dataset.
- Flight prices are based on the available dataset records.
- It does not connect to live airline APIs.
- Flight availability shown in the dataset should not be treated as real-time availability.

---

**Built as a learning project to practise Python, SQL, data analysis, database connectivity, and dashboard development.**
