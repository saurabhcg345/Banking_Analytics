
import csv
import getpass
from pathlib import Path

import mysql.connector

# Project folders
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "cleaned_data"

# Import order respects foreign-key relationships
TABLES = {
    "Branch_Master": [
        "Branch_ID", "Branch_Name", "City", "State",
        "Region", "Branch_Manager", "Opening_Date"
    ],
    "Customer_Master": [
        "Customer_ID", "First_Name", "Last_Name", "DOB",
        "Gender", "City", "State", "Occupation",
        "Annual_Income", "Customer_Since", "Customer_Segment",
        "Risk_Category", "Credit_Score"
    ],
    "Employee_Master": [
        "Employee_ID", "Employee_Name", "Branch_ID",
        "Department", "Designation"
    ],
    "Account_Master": [
        "Account_ID", "Customer_ID", "Branch_ID",
        "Account_Type", "Open_Date", "Balance",
        "Status", "Minimum_Balance"
    ],
    "Loan_Master": [
        "Loan_ID", "Customer_ID", "Branch_ID", "Loan_Type",
        "Application_Date", "Approval_Date", "Loan_Amount",
        "Interest_Rate", "Tenure_Months", "Status",
        "Outstanding_Amount"
    ],
    "Transaction_Fact": [
        "Transaction_ID", "Account_ID", "Customer_ID",
        "Transaction_Date", "Transaction_Type", "Channel",
        "Amount", "Merchant_Category", "City", "Status"
    ],
    "Loan_Payment_Fact": [
        "Payment_ID", "Loan_ID", "Customer_ID", "Due_Date",
        "Payment_Date", "EMI_Amount", "Principal", "Interest",
        "Payment_Status", "Days_Past_Due"
    ]
}

BATCH_SIZE = 5000


def import_table(cursor, connection, table, columns):
    file_path = DATA_DIR / f"{table}.csv"

    if not file_path.exists():
        raise FileNotFoundError(f"File not found: {file_path}")

    column_sql = ", ".join(f"`{col}`" for col in columns)
    placeholders = ", ".join(["%s"] * len(columns))

    query = (
        f"INSERT INTO `{table}` ({column_sql}) "
        f"VALUES ({placeholders})"
    )

    total = 0
    batch = []

    print(f"\nImporting {table}...")

    with open(file_path, "r", encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file)

        missing_columns = set(columns) - set(reader.fieldnames or [])
        if missing_columns:
            raise ValueError(
                f"{table}: Missing CSV columns: {missing_columns}"
            )

        for row in reader:
            values = tuple(
                row[col].strip() if row[col] and row[col].strip() else None
                for col in columns
            )

            batch.append(values)

            if len(batch) >= BATCH_SIZE:
                cursor.executemany(query, batch)
                connection.commit()
                total += len(batch)
                batch.clear()
                print(f"  Imported {total:,} records...")

        if batch:
            cursor.executemany(query, batch)
            connection.commit()
            total += len(batch)

    print(f"Completed {table}: {total:,} records")
    return total


def main():
    print("ABC BANK - BULK CSV IMPORT")
    print("--------------------------------")

    password = getpass.getpass("Enter MySQL root password: ")

    connection = None

    try:
        connection = mysql.connector.connect(
            host="localhost",
            user="root",
            password=password,
            database="ABC_Bank_Analytics"
        )

        cursor = connection.cursor()
        results = {}

        for table, columns in TABLES.items():
            results[table] = import_table(
                cursor, connection, table, columns
            )

        print("\n--------------------------------")
        print("ALL IMPORTS COMPLETED!")
        print("--------------------------------")

        for table, count in results.items():
            print(f"{table}: {count:,}")

        print(f"\nTOTAL RECORDS IMPORTED: {sum(results.values()):,}")

        cursor.close()

    except Exception as error:
        if connection:
            connection.rollback()

        print("\nIMPORT STOPPED!")
        print("Error:", error)
        print("Check the error before attempting another import.")

    finally:
        if connection and connection.is_connected():
            connection.close()


if __name__ == "__main__":
    main()
