
import mysql.connector
import pandas as pd


# =====================================
# DATABASE CONNECTION
# =====================================

def get_connection():

    try:
        conn = mysql.connector.connect(
            host="localhost",
            user="root",
            password="your_password",
            database="travel_expense_db"
        )

        return conn

    except mysql.connector.Error as error:

        print("Database Connection Error:", error)
        return None


# =====================================
# ADD EXPENSE
# =====================================

def add_expense(
    travel_date,
    destination,
    category,
    amount,
    payment_method,
    description
):

    conn = get_connection()

    if conn is None:
        return False

    cursor = None

    try:

        cursor = conn.cursor()

        query = """
        INSERT INTO expenses
        (travel_date, destination, category,
         amount, payment_method, description)
        VALUES (%s, %s, %s, %s, %s, %s)
        """

        values = (
            travel_date,
            destination,
            category,
            amount,
            payment_method,
            description
        )

        cursor.execute(query, values)
        conn.commit()

        return True

    except mysql.connector.Error as error:

        print("Insert Error:", error)
        return False

    finally:

        if cursor:
            cursor.close()

        conn.close()


# =====================================
# FETCH EXPENSES
# =====================================

def fetch_expenses():

    conn = get_connection()

    if conn is None:
        return pd.DataFrame()

    try:

        query = """
        SELECT * FROM expenses
        ORDER BY travel_date DESC
        """

        df = pd.read_sql(query, conn)

        return df

    except Exception as error:

        print("Fetch Error:", error)
        return pd.DataFrame()

    finally:
        conn.close()


# =====================================
# UPDATE EXPENSE
# =====================================

def update_expense(
    expense_id,
    travel_date,
    destination,
    category,
    amount,
    payment_method,
    description
):

    conn = get_connection()

    if conn is None:
        return False

    cursor = None

    try:

        cursor = conn.cursor()

        query = """
        UPDATE expenses
        SET travel_date = %s,
            destination = %s,
            category = %s,
            amount = %s,
            payment_method = %s,
            description = %s
        WHERE expense_id = %s
        """

        values = (
            travel_date,
            destination,
            category,
            amount,
            payment_method,
            description,
            expense_id
        )

        cursor.execute(query, values)
        conn.commit()

        return cursor.rowcount > 0

    except mysql.connector.Error as error:

        print("Update Error:", error)
        return False

    finally:

        if cursor:
            cursor.close()

        conn.close()


# =====================================
# DELETE EXPENSE
# =====================================

def delete_expense(expense_id):

    conn = get_connection()

    if conn is None:
        return False

    cursor = None

    try:

        cursor = conn.cursor()

        query = """
        DELETE FROM expenses
        WHERE expense_id = %s
        """

        cursor.execute(query, (expense_id,))
        conn.commit()

        return cursor.rowcount > 0

    except mysql.connector.Error as error:

        print("Delete Error:", error)
        return False

    finally:

        if cursor:
            cursor.close()

        conn.close()


# =====================================
# TOTAL EXPENSES
# =====================================

def get_total_expenses():

    conn = get_connection()

    if conn is None:
        return 0

    cursor = None

    try:

        cursor = conn.cursor()

        query = "SELECT SUM(amount) FROM expenses"

        cursor.execute(query)

        result = cursor.fetchone()

        return float(result[0]) if result[0] is not None else 0

    except mysql.connector.Error as error:

        print("Total Expense Error:", error)
        return 0

    finally:

        if cursor:
            cursor.close()

        conn.close()


# =====================================
# SAVE MONTHLY BUDGET
# =====================================

def save_monthly_budget(budget_month, budget_amount):

    conn = get_connection()

    if conn is None:
        return False

    cursor = None

    try:

        cursor = conn.cursor()

        query = """
        INSERT INTO monthly_budgets
        (budget_month, budget_amount)
        VALUES (%s, %s)
        ON DUPLICATE KEY UPDATE
        budget_amount = VALUES(budget_amount)
        """

        values = (
            budget_month,
            budget_amount
        )

        cursor.execute(query, values)
        conn.commit()

        return True

    except mysql.connector.Error as error:

        print("Budget Save Error:", error)
        return False

    finally:

        if cursor:
            cursor.close()

        conn.close()


# =====================================
# GET MONTHLY BUDGET
# =====================================

def get_monthly_budget(budget_month):

    conn = get_connection()

    if conn is None:
        return None

    cursor = None

    try:

        cursor = conn.cursor()

        query = """
        SELECT budget_amount
        FROM monthly_budgets
        WHERE budget_month = %s
        """

        cursor.execute(query, (budget_month,))

        result = cursor.fetchone()

        if result:
            return float(result[0])

        return None

    except mysql.connector.Error as error:

        print("Budget Fetch Error:", error)
        return None

    finally:

        if cursor:
            cursor.close()

        conn.close()


# =====================================
# TEST DATABASE CONNECTION
# =====================================

if __name__ == "__main__":

    print("Testing MySQL Connection...")

    conn = get_connection()

    if conn is not None and conn.is_connected():

        print("MySQL Database Connected Successfully!")

        conn.close()

        data = fetch_expenses()

        print("\nALL TRAVEL EXPENSES:")

        print(
            data.to_string(index=False)
            if not data.empty
            else "No records found"
        )

        print("\nTotal Records:", len(data))

        print("Total Expenses: Rs.", get_total_expenses())

    else:

        print("MySQL Connection Failed!")
