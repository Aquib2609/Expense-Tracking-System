import mysql.connector
from contextlib import contextmanager

# -----------------------------------------------------
# 1. CONTEXT MANAGER TO CREATE DB CONNECTION + CURSOR
# -----------------------------------------------------
@contextmanager
def get_db_cursor(commit=False):
    """
    Creates a database connection and returns a cursor.
    Automatically commits (if required) and closes connection.
    """
    # Connect to MySQL database
    connection = mysql.connector.connect(
        host="localhost",
        user="root",
        password="root",
        database="expense_manager"
    )

    # Use dictionary=True to return rows as Python dicts
    cursor = connection.cursor(dictionary=True)

    try:
        yield cursor   # Give the cursor to the calling function
    finally:
        # Commit only if needed (for INSERT, UPDATE, DELETE)
        if commit:
            connection.commit()

        # Always close cursor and connection
        cursor.close()
        connection.close()

# -----------------------------------------------------
# 2. INSERT EXPENSE
# -----------------------------------------------------
def insert_expense(expense_date, amount, category, notes):
    """
    Inserts a single expense into the database.
    """
    with get_db_cursor(commit=True) as cursor:
        cursor.execute(
            """
            INSERT INTO expenses (expense_date, amount, category, notes)
            VALUES (%s, %s, %s, %s)
            """,
            (expense_date, amount, category, notes)
        )

# -----------------------------------------------------
# 3. DELETE EXPENSES FOR SPECIFIC DATE
# -----------------------------------------------------
def delete_expenses_for_date(expense_date):
    """
    Deletes all expenses for a specific date.
    """
    with get_db_cursor(commit=True) as cursor:
        cursor.execute(
            "DELETE FROM expenses WHERE expense_date = %s",
            (expense_date,)
        )

# -----------------------------------------------------
# 4. FETCH EXPENSES FOR A SPECIFIC DATE
# -----------------------------------------------------
def fetch_expenses_for_date(expense_date):
    """
    Returns a list of all expenses for a given date.
    """
    with get_db_cursor() as cursor:
        cursor.execute(
            "SELECT * FROM expenses WHERE expense_date = %s",
            (expense_date,)
        )
        expenses = cursor.fetchall()   # returns list of dicts
        return expenses


# -----------------------------------------------------
# 4. FETCH THE EXPENSE SUMMARY (this is for the analytics graph that we will be adding in the frontend)
# -----------------------------------------------------

def fetch_expense_summary(start_date, end_date):
    with get_db_cursor() as cursor:
        cursor.execute("""SELECT category,SUM(amount) as total
                            FROM expenses WHERE expense_date BETWEEN %s AND %s
                            GROUP BY category ORDER BY total DESC;""", (start_date, end_date))

        data = cursor.fetchall()
        return data

# -----------------------------------------------------
# 5. Example Usage (Optional)
# -----------------------------------------------------
# if __name__ == "__main__":
#
#     # # Insert sample data
#     # insert_expense("2025-01-10", 500, "Food", "Lunch at restaurant")
#     # insert_expense("2025-01-10", 1200, "Shopping", "Groceries")
#     #
#     # # Fetch and print
#     # rows = fetch_expenses_for_date("2025-01-10")
#     # print("\nExpenses for 2025-01-10:")
#     # for r in rows:
#     #     print(r)
#
#     # Delete all expenses for date
#     # delete_expenses_for_date("2025-01-10")
#
#     expense_data=fetch_expense_summary('2024-08-01', '2024-08-05')
#     print(expense_data)



