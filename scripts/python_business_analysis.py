
import os
import getpass
import pandas as pd
import mysql.connector

# ==========================================
# ABC BANK - PYTHON BUSINESS ANALYSIS
# ==========================================

print("=" * 60)
print("ABC BANK - PYTHON BUSINESS ANALYSIS")
print("=" * 60)

password = getpass.getpass("Enter MySQL root password: ")

connection = None

queries = {
    "Customer_Segments": """
        SELECT Customer_Segment, COUNT(*) AS Total_Customers
        FROM DimCustomer
        GROUP BY Customer_Segment
        ORDER BY Total_Customers DESC
    """,

    "Customer_Risk": """
        SELECT Risk_Category, COUNT(*) AS Total_Customers
        FROM DimCustomer
        GROUP BY Risk_Category
        ORDER BY Total_Customers DESC
    """,

    "Account_Types": """
        SELECT Account_Type, COUNT(*) AS Total_Accounts
        FROM DimAccount
        GROUP BY Account_Type
        ORDER BY Total_Accounts DESC
    """,

    "Account_Balances": """
        SELECT Account_Type,
               COUNT(*) AS Total_Accounts,
               ROUND(AVG(Balance), 2) AS Average_Balance,
               ROUND(SUM(Balance), 2) AS Total_Balance
        FROM ABC_Bank_Analytics.Account_Master
        GROUP BY Account_Type
        ORDER BY Total_Balance DESC
    """,

    "Transaction_Channels": """
        SELECT Channel,
               COUNT(*) AS Total_Transactions,
               ROUND(SUM(Amount), 2) AS Transaction_Value
        FROM FactTransaction
        GROUP BY Channel
        ORDER BY Total_Transactions DESC
    """,

    "Transaction_Types": """
        SELECT Transaction_Type,
               COUNT(*) AS Total_Transactions,
               ROUND(SUM(Amount), 2) AS Transaction_Value
        FROM FactTransaction
        GROUP BY Transaction_Type
        ORDER BY Total_Transactions DESC
    """,

    "Monthly_Transactions": """
        SELECT DATE_FORMAT(Transaction_Date, '%Y-%m') AS Transaction_Month,
               COUNT(*) AS Total_Transactions,
               ROUND(SUM(Amount), 2) AS Transaction_Value
        FROM FactTransaction
        GROUP BY DATE_FORMAT(Transaction_Date, '%Y-%m')
        ORDER BY Transaction_Month
    """,

    "Transaction_Status": """
        SELECT Status, COUNT(*) AS Total_Transactions
        FROM FactTransaction
        GROUP BY Status
        ORDER BY Total_Transactions DESC
    """,

    "Loan_Types": """
        SELECT Loan_Type,
               COUNT(*) AS Total_Loans,
               ROUND(SUM(Loan_Amount), 2) AS Total_Loan_Amount,
               ROUND(SUM(Outstanding_Amount), 2) AS Total_Outstanding
        FROM ABC_Bank_Analytics.Loan_Master
        GROUP BY Loan_Type
        ORDER BY Total_Loan_Amount DESC
    """,

    "Loan_Status": """
        SELECT Status,
               COUNT(*) AS Total_Applications,
               ROUND(SUM(Loan_Amount), 2) AS Applied_Amount
        FROM ABC_Bank_Analytics.Loan_Master
        GROUP BY Status
        ORDER BY Total_Applications DESC
    """,

    "Loan_Payment_Status": """
        SELECT Payment_Status,
               COUNT(*) AS Total_Payments,
               ROUND(SUM(EMI_Amount), 2) AS Total_EMI_Amount,
               ROUND(AVG(Days_Past_Due), 2) AS Average_Days_Past_Due
        FROM FactLoanPayment
        GROUP BY Payment_Status
        ORDER BY Total_Payments DESC
    """,

    "Delinquency_Analysis": """
        SELECT
            CASE
                WHEN Days_Past_Due = 0 THEN 'Current'
                WHEN Days_Past_Due BETWEEN 1 AND 30 THEN '1-30 Days'
                WHEN Days_Past_Due BETWEEN 31 AND 60 THEN '31-60 Days'
                WHEN Days_Past_Due BETWEEN 61 AND 90 THEN '61-90 Days'
                ELSE 'Above 90 Days'
            END AS Delinquency_Bucket,
            COUNT(*) AS Total_Payments
        FROM FactLoanPayment
        GROUP BY Delinquency_Bucket
        ORDER BY MIN(Days_Past_Due)
    """,

    "Branch_Performance": """
        SELECT
            B.Branch_ID,
            B.Branch_Name,
            B.City,
            COUNT(L.Loan_ID) AS Total_Loans,
            ROUND(SUM(L.Loan_Amount), 2) AS Total_Loan_Amount,
            ROUND(SUM(L.Outstanding_Amount), 2) AS Total_Outstanding
        FROM ABC_Bank_Analytics.Branch_Master B
        LEFT JOIN ABC_Bank_Analytics.Loan_Master L
            ON B.Branch_ID = L.Branch_ID
        GROUP BY B.Branch_ID, B.Branch_Name, B.City
        ORDER BY Total_Loan_Amount DESC
    """,

    "Segment_Transactions": """
        SELECT
            C.Customer_Segment,
            COUNT(T.Transaction_ID) AS Total_Transactions,
            ROUND(SUM(T.Amount), 2) AS Transaction_Value
        FROM FactTransaction T
        JOIN DimCustomer C
            ON T.Customer_Key = C.Customer_Key
        GROUP BY C.Customer_Segment
        ORDER BY Transaction_Value DESC
    """,

    "Overall_KPIs": """
        SELECT
            (SELECT COUNT(*) FROM DimCustomer) AS Total_Customers,
            (SELECT COUNT(*) FROM DimAccount) AS Total_Accounts,
            (SELECT COUNT(*) FROM FactTransaction) AS Total_Transactions,
            (SELECT COUNT(*) FROM ABC_Bank_Analytics.Loan_Master) AS Total_Loans,
            (SELECT COUNT(*) FROM FactLoanPayment) AS Total_Loan_Payments
    """
}

output_folder = os.path.join(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
    "documentation",
    "Python_Analysis_Reports"
)

os.makedirs(output_folder, exist_ok=True)

try:
    connection = mysql.connector.connect(
        host="localhost",
        user="root",
        password=password,
        database="ABC_Bank_DW"
    )

    print("\nDatabase connection successful!")

    successful = 0
    failed = 0

    for report_name, query in queries.items():
        try:
            df = pd.read_sql_query(query, connection)

            file_path = os.path.join(
                output_folder,
                report_name + ".csv"
            )

            df.to_csv(file_path, index=False)

            print(f"PASS: {report_name} | {len(df)} rows")
            successful += 1

        except Exception as error:
            print(f"FAILED: {report_name} | {error}")
            failed += 1

    print("\n" + "=" * 60)
    print("PYTHON BUSINESS ANALYSIS SUMMARY")
    print("=" * 60)
    print(f"Reports generated: {successful}")
    print(f"Reports failed: {failed}")
    print(f"Output folder: {output_folder}")

    with open(
        os.path.join(output_folder, "Analysis_Summary.txt"),
        "w",
        encoding="utf-8"
    ) as file:
        file.write("ABC BANK - PYTHON BUSINESS ANALYSIS\n")
        file.write("=" * 45 + "\n")
        file.write(f"Reports generated: {successful}\n")
        file.write(f"Reports failed: {failed}\n")
        file.write(f"Output folder: {output_folder}\n")

    print("\nAnalysis completed.")

except mysql.connector.Error as error:
    print("\nDATABASE CONNECTION ERROR:", error)

finally:
    if connection and connection.is_connected():
        connection.close()
        print("Database connection closed.")
