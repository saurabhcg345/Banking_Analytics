
import streamlit as st
import pandas as pd
import plotly.express as px
import mysql.connector
from datetime import date

st.set_page_config(
    page_title="ABC Bank | Analytics",
    page_icon="🏦",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --------------------------------------------------
# DESIGN
# --------------------------------------------------

st.markdown("""
<style>

/* ==========================================
   GLOBAL FILTERS - SIDEBAR INPUT FIX
   ========================================== */

/* Multiselect and dropdown control backgrounds */
[data-testid="stSidebar"] [data-baseweb="select"] > div {
    background-color: #1E293B !important;
    border: 1px solid #64748B !important;
    color: #FFFFFF !important;
}

/* Selected values */
[data-testid="stSidebar"] [data-baseweb="select"] span {
    color: #FFFFFF !important;
    -webkit-text-fill-color: #FFFFFF !important;
}

/* Empty selection placeholder */
[data-testid="stSidebar"] [data-baseweb="select"] input {
    color: #FFFFFF !important;
    -webkit-text-fill-color: #FFFFFF !important;
}

/* Placeholder text */
[data-testid="stSidebar"] [data-baseweb="select"] input::placeholder {
    color: #000000 !important;
    -webkit-text-fill-color: #000000 !important;
    opacity: 1 !important;
}

/* Dropdown arrow and clear icons */
[data-testid="stSidebar"] [data-baseweb="select"] svg {
    fill: #FFFFFF !important;
    color: #FFFFFF !important;
}

/* Dropdown menu */
[data-baseweb="popover"],
[data-baseweb="menu"],
[data-baseweb="list"] {
    background-color: #1E293B !important;
}

/* Dropdown options */
[role="option"] {
    background-color: #1E293B !important;
    color: #FFFFFF !important;
}

[role="option"]:hover {
    background-color: #334155 !important;
}

/* Date range input */
[data-testid="stSidebar"] [data-testid="stDateInput"] input {
    background-color: #1E293B !important;
    color: #FFFFFF !important;
    -webkit-text-fill-color: #FFFFFF !important;
    border: 1px solid #64748B !important;
}

/* Date input calendar icon */
[data-testid="stSidebar"] [data-testid="stDateInput"] svg {
    fill: #FFFFFF !important;
    color: #FFFFFF !important;
}

/* Focus effect */
[data-testid="stSidebar"] [data-baseweb="select"] > div:focus-within,
[data-testid="stSidebar"] [data-testid="stDateInput"] input:focus {
    border-color: #38BDF8 !important;
    box-shadow: 0 0 0 1px #38BDF8 !important;
}

/* ==========================================
   DATABASE CONNECTION MESSAGE
   ========================================== */

[data-testid="stSidebar"] [data-testid="stAlert"] {
    background-color: #164E63 !important;
    background: #164E63 !important;
    border: 1px solid #38BDF8 !important;
    border-radius: 8px !important;
}

[data-testid="stSidebar"] [data-testid="stAlert"] * {
    color: #FFFFFF !important;
    -webkit-text-fill-color: #FFFFFF !important;
    background-color: transparent !important;
}

[data-testid="stSidebar"] [data-testid="stAlert"] svg {
    color: #FFFFFF !important;
    fill: #FFFFFF !important;
}

/* Main page alerts */
[data-testid="stAlert"] {
    border-radius: 8px !important;
}

/* ==========================================
   MAIN APPLICATION
   ========================================== */

.stApp {
    background: #F3F6FA;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background: #102A43;
}

[data-testid="stSidebar"] * {
    color: white !important;
}

/* Text inputs, password inputs and number inputs */
.stTextInput input,
.stNumberInput input,
.stTextArea textarea,
.stDateInput input,
[data-baseweb="input"] input,
[data-baseweb="textarea"] textarea {
    background-color: #1E293B !important;
    color: #F8FAFC !important;
    -webkit-text-fill-color: #F8FAFC !important;
    border: 1px solid #64748B !important;
    border-radius: 8px !important;
}

/* Input focus */
.stTextInput input:focus,
.stNumberInput input:focus,
.stTextArea textarea:focus,
.stDateInput input:focus {
    border-color: #38BDF8 !important;
    box-shadow: 0 0 0 1px #38BDF8 !important;
}

/* General placeholder */
input::placeholder,
textarea::placeholder {
    color: #CBD5E1 !important;
    -webkit-text-fill-color: #CBD5E1 !important;
    opacity: 1 !important;
}

/* Dropdown and multiselect */
[data-baseweb="select"] > div {
    background-color: #1E293B !important;
    color: #F8FAFC !important;
    border-color: #64748B !important;
}

/* Selected dropdown text */
[data-baseweb="select"] span {
    color: #F8FAFC !important;
}

/* Dropdown popup */
[data-baseweb="popover"],
[data-baseweb="menu"],
[data-baseweb="list"] {
    background-color: #1E293B !important;
}

/* Dropdown options */
[role="option"] {
    background-color: #1E293B !important;
    color: #F8FAFC !important;
}

[role="option"]:hover {
    background-color: #334155 !important;
}

/* Multiselect selected tags */
[data-baseweb="tag"] {
    background-color: #176B87 !important;
}

[data-baseweb="tag"] span {
    color: white !important;
}

/* Date picker calendar */
[data-baseweb="calendar"] {
    background-color: #1E293B !important;
    color: #F8FAFC !important;
}

/* Sidebar labels */
[data-testid="stSidebar"] label {
    color: #F8FAFC !important;
}

/* Metrics */
[data-testid="stMetric"] {
    background: white;
    padding: 18px;
    border-radius: 12px;
    border: 1px solid #E2E8F0;
}

/* Headings */
h1, h2, h3 {
    color: #102A43;
}

.block-container {
    padding-top: 1.5rem;
}

/* Charts */
div[data-testid="stPlotlyChart"] {
    background: white;
    border-radius: 12px;
    padding: 8px;
}

/* ==========================================
   FINAL DATABASE ALERT OVERRIDE
   Keep this after all other sidebar CSS
   ========================================== */

[data-testid="stSidebar"] [data-testid="stAlert"] {
    background: #164E63 !important;
    background-color: #164E63 !important;
    border: 1px solid #38BDF8 !important;
}

[data-testid="stSidebar"] [data-testid="stAlert"] p,
[data-testid="stSidebar"] [data-testid="stAlert"] span,
[data-testid="stSidebar"] [data-testid="stAlert"] div {
    color: #FFFFFF !important;
    -webkit-text-fill-color: #FFFFFF !important;
    background: transparent !important;
}

[data-testid="stSidebar"] [data-testid="stAlert"] svg {
    color: #FFFFFF !important;
    fill: #FFFFFF !important;
}

</style>
""", unsafe_allow_html=True)


# --------------------------------------------------
# DATABASE
# --------------------------------------------------

@st.cache_data(ttl=300, show_spinner=False)
def run_query(sql, params, password):
    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password=password,
        database="ABC_Bank_DW"
    )

    try:
        return pd.read_sql(sql, conn, params=params)
    finally:
        conn.close()


def query(sql, params=()):
    return run_query(sql, tuple(params), db_password)


# --------------------------------------------------
# SIDEBAR
# --------------------------------------------------

st.sidebar.markdown("# 🏦 ABC BANK")
st.sidebar.caption("ANALYTICS & INTELLIGENCE")
st.sidebar.markdown("---")

db_password = st.sidebar.text_input(
    "MySQL root password",
    type="password"
)

if not db_password:
    st.title("ABC Bank Analytics")
    st.info(
        "Enter your MySQL password in the sidebar "
        "to connect to the Data Warehouse."
    )
    st.stop()

try:
    query("SELECT 1 AS connection_status")
except Exception as e:
    st.error(f"Database connection failed: {e}")
    st.stop()

st.sidebar.success("Database connected")

page = st.sidebar.radio(
    "NAVIGATION",
    [
        "Executive Overview",
        "Customer Analytics",
        "Account Analytics",
        "Loan Analytics",
        "Transaction Analytics"
    ]
)

st.sidebar.markdown("---")
st.sidebar.caption("GLOBAL FILTERS")

segments = query("""
    SELECT DISTINCT Customer_Segment
    FROM dimcustomer
    WHERE Customer_Segment IS NOT NULL
    ORDER BY Customer_Segment
""")["Customer_Segment"].tolist()

risks = query("""
    SELECT DISTINCT Risk_Category
    FROM dimcustomer
    WHERE Risk_Category IS NOT NULL
    ORDER BY Risk_Category
""")["Risk_Category"].tolist()

channels = query("""
    SELECT DISTINCT Channel
    FROM facttransaction
    WHERE Channel IS NOT NULL
    ORDER BY Channel
""")["Channel"].tolist()

selected_segments = st.sidebar.multiselect(
    "Customer Segment",
    segments,
    default=segments
)

selected_risks = st.sidebar.multiselect(
    "Risk Category",
    risks,
    default=risks
)

selected_channels = st.sidebar.multiselect(
    "Transaction Channel",
    channels,
    default=channels
)

# Transaction date range
date_limits = query("""
    SELECT MIN(DATE(Transaction_Date)) AS min_date,
           MAX(DATE(Transaction_Date)) AS max_date
    FROM facttransaction
""")

min_date = pd.to_datetime(
    date_limits.iloc[0]["min_date"]
).date()

max_date = pd.to_datetime(
    date_limits.iloc[0]["max_date"]
).date()

date_range = st.sidebar.date_input(
    "Transaction Date Range",
    value=(min_date, max_date),
    min_value=min_date,
    max_value=max_date
)

if isinstance(date_range, (tuple, list)) and len(date_range) == 2:
    start_date, end_date = date_range
else:
    start_date, end_date = min_date, max_date

if start_date > end_date:
    st.sidebar.error("Invalid date range.")
    st.stop()


# --------------------------------------------------
# GLOBAL FILTER LOGIC
# --------------------------------------------------

def build_filters(include_channel=False):

    conditions = [
        "DATE(f.Transaction_Date) BETWEEN %s AND %s"
    ]

    params = [start_date, end_date]

    if selected_segments:
        placeholders = ",".join(
            ["%s"] * len(selected_segments)
        )
        conditions.append(
            f"c.Customer_Segment IN ({placeholders})"
        )
        params.extend(selected_segments)
    else:
        conditions.append("1=0")

    if selected_risks:
        placeholders = ",".join(
            ["%s"] * len(selected_risks)
        )
        conditions.append(
            f"c.Risk_Category IN ({placeholders})"
        )
        params.extend(selected_risks)
    else:
        conditions.append("1=0")

    if include_channel:
        if selected_channels:
            placeholders = ",".join(
                ["%s"] * len(selected_channels)
            )
            conditions.append(
                f"f.Channel IN ({placeholders})"
            )
            params.extend(selected_channels)
        else:
            conditions.append("1=0")

    return " AND ".join(conditions), params


tx_where, tx_params = build_filters(True)
customer_where, customer_params = build_filters(False)

st.sidebar.markdown("---")
st.sidebar.caption("ABC BANK | MANAGEMENT REPORTING")
st.sidebar.caption("Data source: ABC_Bank_DW")


# --------------------------------------------------
# HEADER
# --------------------------------------------------

st.title("🏦 ABC Bank | " + page)

st.caption(
    "Retail Banking Customer & Loan Analytics System"
)

st.markdown("---")


# --------------------------------------------------
# EXECUTIVE OVERVIEW
# --------------------------------------------------

if page == "Executive Overview":

    kpi1, kpi2, kpi3, kpi4 = st.columns(4)

    total_customers = query("""
        SELECT COUNT(*) AS total
        FROM dimcustomer
    """).iloc[0]["total"]

    high_risk = query("""
        SELECT COUNT(*) AS total
        FROM dimcustomer
        WHERE Risk_Category = 'High'
    """).iloc[0]["total"]

    total_accounts = query("""
        SELECT COUNT(*) AS total
        FROM dimaccount
    """).iloc[0]["total"]

    transaction_kpis = query(f"""
        SELECT COUNT(*) AS total,
               COALESCE(SUM(f.Amount),0) AS amount
        FROM facttransaction f
        JOIN dimcustomer c
          ON f.Customer_Key = c.Customer_Key
        WHERE {tx_where}
    """, tx_params)

    total_transactions = transaction_kpis.iloc[0]["total"]
    transaction_value = transaction_kpis.iloc[0]["amount"]

    kpi1.metric(
        "Total Customers",
        f"{total_customers:,}"
    )

    kpi2.metric(
        "High Risk Customers",
        f"{high_risk:,}"
    )

    kpi3.metric(
        "Total Accounts",
        f"{total_accounts:,}"
    )

    kpi4.metric(
        "Transaction Value",
        f"₹{transaction_value:,.0f}"
    )

    st.markdown("### Transaction Performance")

    col1, col2 = st.columns(2)

    monthly = query(f"""
        SELECT DATE_FORMAT(
                   f.Transaction_Date,'%Y-%m'
               ) AS Month,
               COUNT(*) AS Transactions,
               SUM(f.Amount) AS Amount
        FROM facttransaction f
        JOIN dimcustomer c
          ON f.Customer_Key = c.Customer_Key
        WHERE {tx_where}
        GROUP BY DATE_FORMAT(
            f.Transaction_Date,'%Y-%m'
        )
        ORDER BY Month
    """, tx_params)

    with col1:

        st.markdown("#### Monthly Transaction Value")

        if not monthly.empty:

            fig = px.line(
                monthly,
                x="Month",
                y="Amount",
                markers=True,
                labels={
                    "Amount": "Transaction Value (₹)"
                },
                template="plotly_white"
            )

            fig.update_traces(line_color="#176B87")

            st.plotly_chart(
                fig,
                use_container_width=True
            )
        else:
            st.info("No transactions for selected filters.")

    with col2:

        st.markdown("#### Customer Segments")

        segment_data = query("""
            SELECT Customer_Segment,
                   COUNT(*) AS Customers
            FROM dimcustomer
            GROUP BY Customer_Segment
            ORDER BY Customers DESC
        """)

        fig = px.pie(
            segment_data,
            names="Customer_Segment",
            values="Customers",
            hole=0.55,
            template="plotly_white"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    col3, col4 = st.columns(2)

    with col3:

        st.markdown("#### Transaction Channels")

        channel_data = query(f"""
            SELECT f.Channel,
                   COUNT(*) AS Transactions
            FROM facttransaction f
            JOIN dimcustomer c
              ON f.Customer_Key = c.Customer_Key
            WHERE {tx_where}
            GROUP BY f.Channel
            ORDER BY Transactions DESC
        """, tx_params)

        fig = px.bar(
            channel_data,
            x="Channel",
            y="Transactions",
            color="Channel",
            template="plotly_white"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    with col4:

        st.markdown("#### Loan Application Status")

        loan_data = query("""
            SELECT Status,
                   COUNT(*) AS Loans
            FROM dimloan
            GROUP BY Status
            ORDER BY Loans DESC
        """)

        fig = px.pie(
            loan_data,
            names="Status",
            values="Loans",
            hole=0.5,
            template="plotly_white"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    st.metric(
        "Transactions in Selected Period",
        f"{total_transactions:,}"
    )

# --------------------------------------------------
# CUSTOMER ANALYTICS
# --------------------------------------------------

elif page == "Customer Analytics":

    customer_data = query("""
        SELECT Customer_Segment,
               Risk_Category,
               COUNT(*) AS Customers,
               AVG(Annual_Income) AS Average_Income,
               AVG(Credit_Score) AS Average_Credit_Score
        FROM dimcustomer
        GROUP BY Customer_Segment, Risk_Category
        ORDER BY Customer_Segment, Risk_Category
    """)

    col1, col2 = st.columns(2)

    with col1:

        st.markdown("### Customer Segment Distribution")

        segment_chart = (
            customer_data.groupby(
                "Customer_Segment",
                as_index=False
            )["Customers"].sum()
        )

        fig = px.bar(
            segment_chart,
            x="Customer_Segment",
            y="Customers",
            color="Customer_Segment",
            template="plotly_white"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    with col2:

        st.markdown("### Risk Distribution")

        risk_data = customer_data.groupby(
            "Risk_Category",
            as_index=False
        )["Customers"].sum()

        fig = px.pie(
            risk_data,
            names="Risk_Category",
            values="Customers",
            hole=0.5,
            template="plotly_white"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    st.markdown("### Customer Income & Credit Profile")

    profile = query("""
        SELECT Customer_Segment,
               COUNT(*) AS Customers,
               ROUND(AVG(Annual_Income),2) AS Average_Income,
               ROUND(AVG(Credit_Score),2) AS Average_Credit_Score
        FROM dimcustomer
        GROUP BY Customer_Segment
        ORDER BY Customers DESC
    """)

    st.dataframe(
        profile,
        use_container_width=True,
        hide_index=True
    )

    st.markdown("### Customer Details")

    details = query("""
        SELECT Customer_ID,
               First_Name,
               Last_Name,
               Customer_Segment,
               Risk_Category,
               Annual_Income,
               Credit_Score,
               City,
               State
        FROM dimcustomer
        ORDER BY Customer_Key
        LIMIT 1000
    """)

    st.dataframe(
        details,
        use_container_width=True,
        hide_index=True
    )

    st.download_button(
        "Download Customer Report",
        details.to_csv(index=False).encode("utf-8"),
        "ABC_Bank_Customer_Report.csv",
        "text/csv"
    )


# --------------------------------------------------
# ACCOUNT ANALYTICS
# --------------------------------------------------

elif page == "Account Analytics":

    account_data = query("""
        SELECT Account_Type,
               Status,
               COUNT(*) AS Accounts,
               AVG(Minimum_Balance) AS Average_Minimum_Balance
        FROM dimaccount
        GROUP BY Account_Type, Status
        ORDER BY Accounts DESC
    """)

    col1, col2 = st.columns(2)

    with col1:

        st.markdown("### Account Types")

        type_data = account_data.groupby(
            "Account_Type",
            as_index=False
        )["Accounts"].sum()

        fig = px.pie(
            type_data,
            names="Account_Type",
            values="Accounts",
            hole=0.5,
            template="plotly_white"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    with col2:

        st.markdown("### Account Status")

        status_data = account_data.groupby(
            "Status",
            as_index=False
        )["Accounts"].sum()

        fig = px.bar(
            status_data,
            x="Status",
            y="Accounts",
            color="Status",
            template="plotly_white"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    st.markdown("### Account Analysis")

    st.dataframe(
        account_data,
        use_container_width=True,
        hide_index=True
    )

    account_details = query("""
        SELECT Account_ID,
               Account_Type,
               Open_Date,
               Status,
               Minimum_Balance
        FROM dimaccount
        ORDER BY Account_Key
        LIMIT 1000
    """)

    st.download_button(
        "Download Account Report",
        account_details.to_csv(index=False).encode("utf-8"),
        "ABC_Bank_Account_Report.csv",
        "text/csv"
    )


# --------------------------------------------------
# LOAN ANALYTICS
# --------------------------------------------------

elif page == "Loan Analytics":

    loan_data = query("""
        SELECT Loan_Type,
               Status,
               COUNT(*) AS Loans,
               AVG(Interest_Rate) AS Average_Interest_Rate,
               AVG(Tenure_Months) AS Average_Tenure
        FROM dimloan
        GROUP BY Loan_Type, Status
        ORDER BY Loans DESC
    """)

    col1, col2 = st.columns(2)

    with col1:

        st.markdown("### Loan Types")

        type_data = loan_data.groupby(
            "Loan_Type",
            as_index=False
        )["Loans"].sum()

        fig = px.bar(
            type_data,
            x="Loan_Type",
            y="Loans",
            color="Loan_Type",
            template="plotly_white"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    with col2:

        st.markdown("### Loan Application Status")

        status_data = loan_data.groupby(
            "Status",
            as_index=False
        )["Loans"].sum()

        fig = px.pie(
            status_data,
            names="Status",
            values="Loans",
            hole=0.5,
            template="plotly_white"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    st.markdown("### Loan Portfolio Summary")

    st.dataframe(
        loan_data,
        use_container_width=True,
        hide_index=True
    )

    payments = query("""
        SELECT Payment_Status,
               COUNT(*) AS Payments,
               SUM(EMI_Amount) AS Total_EMI,
               AVG(Days_Past_Due) AS Average_DPD
        FROM factloanpayment
        GROUP BY Payment_Status
    """)

    st.markdown("### Loan Repayment Performance")

    col1, col2 = st.columns(2)

    with col1:

        fig = px.bar(
            payments,
            x="Payment_Status",
            y="Payments",
            color="Payment_Status",
            template="plotly_white"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    with col2:

        fig = px.bar(
            payments,
            x="Payment_Status",
            y="Total_EMI",
            color="Payment_Status",
            template="plotly_white"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    dpd = query("""
        SELECT
          CASE
            WHEN Days_Past_Due = 0 THEN 'Current'
            WHEN Days_Past_Due BETWEEN 1 AND 30 THEN '1-30 Days'
            WHEN Days_Past_Due BETWEEN 31 AND 60 THEN '31-60 Days'
            WHEN Days_Past_Due BETWEEN 61 AND 90 THEN '61-90 Days'
            WHEN Days_Past_Due > 90 THEN 'Over 90 Days'
            ELSE 'Unknown'
          END AS DPD_Bucket,
          COUNT(*) AS Payments
        FROM factloanpayment
        GROUP BY DPD_Bucket
        ORDER BY MIN(Days_Past_Due)
    """)

    st.markdown("### Days Past Due Analysis")

    fig = px.bar(
        dpd,
        x="DPD_Bucket",
        y="Payments",
        color="DPD_Bucket",
        template="plotly_white"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    st.download_button(
        "Download Loan Report",
        loan_data.to_csv(index=False).encode("utf-8"),
        "ABC_Bank_Loan_Report.csv",
        "text/csv"
    )


# --------------------------------------------------
# TRANSACTION ANALYTICS
# --------------------------------------------------

elif page == "Transaction Analytics":

    transaction_summary = query(f"""
        SELECT COUNT(*) AS Total_Transactions,
               COALESCE(SUM(f.Amount), 0) AS Total_Value,
               COALESCE(AVG(f.Amount), 0) AS Average_Value
        FROM facttransaction f
        JOIN dimcustomer c
          ON f.Customer_Key = c.Customer_Key
        WHERE {tx_where}
    """, tx_params)

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Total Transactions",
        f"{int(transaction_summary.iloc[0]['Total_Transactions']):,}"
    )

    col2.metric(
        "Total Transaction Value",
        f"₹{transaction_summary.iloc[0]['Total_Value']:,.0f}"
    )

    col3.metric(
        "Average Transaction",
        f"₹{transaction_summary.iloc[0]['Average_Value']:,.2f}"
    )

    col1, col2 = st.columns(2)

    with col1:

        st.markdown("### Transaction Type")

        type_data = query(f"""
            SELECT f.Transaction_Type,
                   COUNT(*) AS Transactions
            FROM facttransaction f
            JOIN dimcustomer c
              ON f.Customer_Key = c.Customer_Key
            WHERE {tx_where}
            GROUP BY f.Transaction_Type
            ORDER BY Transactions DESC
        """, tx_params)

        fig = px.bar(
            type_data,
            x="Transaction_Type",
            y="Transactions",
            color="Transaction_Type",
            template="plotly_white"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    with col2:

        st.markdown("### Transaction Status")

        status_data = query(f"""
            SELECT f.Status,
                   COUNT(*) AS Transactions
            FROM facttransaction f
            JOIN dimcustomer c
              ON f.Customer_Key = c.Customer_Key
            WHERE {tx_where}
            GROUP BY f.Status
        """, tx_params)

        fig = px.pie(
            status_data,
            names="Status",
            values="Transactions",
            hole=0.5,
            template="plotly_white"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    st.markdown("### Merchant Category")

    merchant_data = query(f"""
        SELECT f.Merchant_Category,
               COUNT(*) AS Transactions,
               SUM(f.Amount) AS Total_Value
        FROM facttransaction f
        JOIN dimcustomer c
          ON f.Customer_Key = c.Customer_Key
        WHERE {tx_where}
        GROUP BY f.Merchant_Category
        ORDER BY Total_Value DESC
        LIMIT 15
    """, tx_params)

    fig = px.bar(
        merchant_data,
        x="Merchant_Category",
        y="Total_Value",
        color="Total_Value",
        template="plotly_white"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    st.markdown("### Transaction Details")

    transaction_details = query(f"""
        SELECT f.Transaction_ID,
               f.Transaction_Date,
               f.Transaction_Type,
               f.Channel,
               f.Amount,
               f.Merchant_Category,
               f.Status
        FROM facttransaction f
        JOIN dimcustomer c
          ON f.Customer_Key = c.Customer_Key
        WHERE {tx_where}
        ORDER BY f.Transaction_Date DESC
        LIMIT 1000
    """, tx_params)

    st.dataframe(
        transaction_details,
        use_container_width=True,
        hide_index=True
    )

    st.download_button(
        "Download Transaction Report",
        transaction_details.to_csv(index=False).encode("utf-8"),
        "ABC_Bank_Transaction_Report.csv",
        "text/csv"
    )


# --------------------------------------------------
# FOOTER
# --------------------------------------------------

st.markdown("---")

st.caption(
    "ABC Bank Analytics | Management Intelligence Platform | "
    "Powered by Python, Streamlit, MySQL and Plotly"
)
