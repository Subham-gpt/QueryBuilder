import sqlite3
import pandas as pd
import os

print("Welcome to CSV-to-SQL Query Builder!")

# ---------------- Step 1: Take CSV input ----------------
csv_file = input("Enter the path of your CSV file: ").strip()
if not os.path.exists(csv_file):
    print("CSV file not found. Please check the path and run again.")
    exit()

table_name = input("Enter the table name to store in database: ").strip()

db_file = input("Enter database file path (Press Enter for default 'data.db'): ").strip()
if db_file == "":
    db_file = "data.db"

# ---------------- Step 2: Read CSV ----------------
try:
    df = pd.read_csv(csv_file)
except Exception as e:
    print("Error reading CSV:", e)
    exit()

print("\nCSV loaded successfully!")
print("Here are the first 5 rows of your data:")
print(df.head())

# ---------------- Step 3: Save to SQLite ----------------
try:
    connection = sqlite3.connect(db_file)
    df.to_sql(table_name, connection, if_exists="replace", index=False)
    print(f"Data saved into table '{table_name}' in {db_file}")
except Exception as e:
    print("Error saving to database:", e)
    exit()

# ---------------- Step 4: Query Templates Storage ----------------
saved_queries = {}

# ---------------- Step 5: Helper Function ----------------
def get_valid_column(prompt):
    """Ask for a column name that exists in the table."""
    while True:
        col = input(prompt).strip()
        if col in df.columns:
            return col
        print("Column not found. Available columns are:", ", ".join(df.columns))

# ---------------- Step 6: Menu ----------------
while True:
    print("\n--- Menu ---")
    print("1. View data")
    print("2. Aggregate data (SUM, AVG, COUNT, MAX, MIN)")
    print("3. Custom SQL query")
    print("4. Save query template")
    print("5. Run saved query")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        query = f"SELECT * FROM {table_name} LIMIT 10"
        try:
            result = pd.read_sql_query(query, connection)
            print(result)
        except Exception as e:
            print("Error:", e)

    elif choice == "2":
        col = get_valid_column("Enter the column name for aggregation: ")
        agg = input("Enter aggregation function (SUM, AVG, COUNT, MAX, MIN): ").upper()
        group_col = input("Group by column (Press Enter to skip): ").strip()

        if group_col != "":
            if group_col not in df.columns:
                print("Group column not found.")
                continue
            query = f"SELECT `{group_col}`, {agg}(`{col}`) as result FROM {table_name} GROUP BY `{group_col}`"
        else:
            query = f"SELECT {agg}(`{col}`) as result FROM {table_name}"

        try:
            result = pd.read_sql_query(query, connection)
            print(result)
        except Exception as e:
            print("Error:", e)

    elif choice == "3":
        custom_sql = input("Enter your SQL query: ")
        try:
            result = pd.read_sql_query(custom_sql, connection)
            print(result)
        except Exception as e:
            print("Error:", e)

    elif choice == "4":
        name = input("Enter a name for this query: ").strip()
        sql = input("Enter your SQL query: ")
        saved_queries[name] = sql
        print(f"Query '{name}' saved!")

    elif choice == "5":
        if not saved_queries:
            print("No saved queries yet.")
            continue
        print("Saved queries:", ", ".join(saved_queries.keys()))
        name = input("Enter query name to run: ").strip()
        if name not in saved_queries:
            print("No query found with that name.")
            continue
        try:
            result = pd.read_sql_query(saved_queries[name], connection)
            print(result)
        except Exception as e:
            print("Error:", e)

    elif choice == "6":
        print("Exiting program. Goodbye!")
        break

    else:
        print("Invalid choice. Please enter a number between 1 and 6.")

# Close the database connection
connection.close()
