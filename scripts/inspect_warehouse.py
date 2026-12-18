
import mysql.connector
from getpass import getpass

print("\nABC BANK DATA WAREHOUSE INSPECTION")
print("=" * 55)

password = getpass("Enter MySQL root password: ")

try:
    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password=password,
        database="ABC_Bank_DW"
    )

    cursor = conn.cursor()

    cursor.execute("""
        SELECT TABLE_NAME
        FROM INFORMATION_SCHEMA.TABLES
        WHERE TABLE_SCHEMA = 'ABC_Bank_DW'
        ORDER BY TABLE_NAME
    """)

    tables = cursor.fetchall()

    for (table,) in tables:
        print(f"\nTABLE: {table}")
        print("-" * 55)

        cursor.execute(f"SHOW COLUMNS FROM `{table}`")
        columns = cursor.fetchall()

        for column in columns:
            print(f"{column[0]:30} {column[1]}")

        cursor.execute(f"SELECT COUNT(*) FROM `{table}`")
        count = cursor.fetchone()[0]

        print(f"RECORD COUNT: {count:,}")

    cursor.close()
    conn.close()

    print("\nINSPECTION COMPLETED SUCCESSFULLY")

except mysql.connector.Error as error:
    print("\nDATABASE ERROR:", error)
