# QueryBuilder

This is my small project where I learned how to work with **CSV files**, **SQLite database**, and **SQL queries** using Python.  
It is like a small tool where you can load a CSV file into a database and then do different types of queries without writing much SQL manually.  
I made this to practice **Python**, **Pandas**, and **SQL** together.

---

## Features

- **Load CSV file** into a SQLite database.
- **View data** from the table.
- **Aggregate data** using:
  - SUM
  - AVG
  - COUNT
  - MAX
  - MIN
- **Custom SQL queries** (you can write your own).
- **Save query templates** and run them later.
- **Group By support** for aggregations.

---

## Technologies Used
- **Python**
- **Pandas**
- **SQLite3** (Python built-in)
- **Basic SQL**

---

## How to Run
1. Install Python (3.x version).
2. Install Pandas:
   ```bash
   pip install pandas
   ```
3. Save the `project.py` file.
4. Run in terminal:
   ```bash
   python project.py
   ```

---

## Example Usage
```
Welcome to CSV-to-SQL Query Builder!
Enter the path of your CSV file: data.csv
Enter the table name to store in database: sales
Enter database file path (Press Enter for 'data.db'):

CSV loaded successfully!
Here are the first 5 rows of your data:

--- Menu ---
1. View data
2. Aggregate data (SUM, AVG, COUNT, MAX, MIN)
3. Custom SQL query
4. Save query template
5. Run saved query
6. Exit
```

---

## Things I Learned
- How to read CSV with Pandas.
- How to store data into SQLite using Python.
- How to run SQL queries from Python.
- How to validate column names to avoid errors.
- How to make a simple **menu-based program**.

---

## Future Improvements
- Add a simple **GUI**.
- Auto-detect column data types.
- Better error handling.

---
