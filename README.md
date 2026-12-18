\# ABC Bank – Retail Banking Analytics



An end-to-end retail banking analytics project designed to transform synthetic banking data into meaningful business insights through Python, MySQL, data warehousing, SQL and Streamlit.



\## Project Overview



This project simulates a retail banking environment and demonstrates the complete analytics workflow — from synthetic data generation and data cleaning to database integration, warehouse validation and interactive dashboard development.



The solution helps analyze customer profiles, account performance, loan portfolios and transaction activities.



\## Business Objectives



\- Understand customer demographics and customer segmentation.

\- Analyze account balances and account distribution.

\- Monitor loan portfolios and repayment performance.

\- Evaluate transaction trends and financial activity.

\- Improve data reliability through systematic data quality checks.

\- Support data-driven banking decisions through interactive analytics.



\## Technology Stack



| Technology | Purpose |

|---|---|

| Python | Data generation, cleaning and analysis |

| Pandas | Data manipulation |

| NumPy | Numerical operations |

| Faker | Synthetic banking data generation |

| MySQL | Relational database |

| SQL | Business analysis and data extraction |

| Streamlit | Interactive analytics dashboard |

| Git \& GitHub | Version control and project hosting |



\## Project Architecture



```text

Synthetic Data Generation

&#x20;         |

&#x20;         v

Data Profiling \& Validation

&#x20;         |

&#x20;         v

Data Cleaning \& Quality Audits

&#x20;         |

&#x20;         v

MySQL Database Integration

&#x20;         |

&#x20;         v

Data Warehouse

&#x20;         |

&#x20;         v

SQL Business Analysis

&#x20;         |

&#x20;         v

Streamlit Analytics Dashboard

```



\## Dataset Overview



The project contains seven interconnected banking datasets:



| Dataset | Records |

|---|---:|

| Customer | 50,000 |

| Account | 70,000 |

| Branch | 100 |

| Employee | 1,000 |

| Loan | 25,000 |

| Loan Payment | 100,000 |

| Transaction | 1,000,000 |

| \*\*Total\*\* | \*\*1,246,100\*\* |



All datasets were synthetically generated for project and analytical purposes.



\## Data Engineering \& Quality



The data preparation workflow includes:



\- Dataset profiling and inventory.

\- Missing-value analysis and treatment.

\- Duplicate record identification and removal.

\- Invalid credit-score identification and correction.

\- Negative financial-value investigation and correction.

\- Referential integrity validation.

\- Final data quality audits.

\- Date exception identification without inventing missing dates.



\## Data Warehouse



The cleaned banking datasets were imported into MySQL.



The analytical warehouse uses dimension and fact tables to support reporting and business analysis.



Core analytical entities include:



\- Customer

\- Account

\- Branch

\- Employee

\- Loan

\- Transaction

\- Loan Payment



\## Interactive Dashboard



The Streamlit dashboard provides five analytical sections:



1\. Executive Overview

2\. Customer Analytics

3\. Account Analytics

4\. Loan Analytics

5\. Transaction Analytics



The dashboard presents banking KPIs, analytical visualizations and downloadable reports.



\## Repository Structure



```text

Banking\_Analytics/

│

├── dashboard/

│   ├── app.py

│   ├── assets/

│   ├── components/

│   ├── pages/

│   ├── reports/

│   └── utils/

│

├── documentation/

│   ├── SQL business analysis

│   ├── Data dictionary

│   ├── Data profiling reports

│   ├── Data cleaning reports

│   ├── Data quality audits

│   └── Python analysis reports

│

├── scripts/

│   ├── Data generation

│   ├── Data cleaning

│   ├── Data validation

│   ├── MySQL import

│   └── Business analysis

│

├── datasets/       # Excluded from Git

├── cleaned\_data/   # Excluded from Git

└── .gitignore

```



\## Running the Dashboard



Clone the repository:



```bash

git clone https://github.com/saurabhcg345/Banking\_Analytics.git

cd Banking\_Analytics

```



Install the required dependencies:



```bash

pip install streamlit pandas numpy plotly mysql-connector-python

```



Configure your MySQL connection according to your local database setup.



Run the application:



```bash

streamlit run dashboard/app.py

```



\*\*Note:\*\* The raw and cleaned datasets are excluded from the GitHub repository. The database and dataset setup must be completed separately before running the dashboard.



\## Project Status



\*\*Version One – Completed\*\*



The initial end-to-end analytics workflow, MySQL integration, data warehouse validation and five-section Streamlit dashboard have been developed.



\## Author



\*\*Saurabh C. Ganorkar\*\*



GitHub: https://github.com/saurabhcg345



\---



\*Built to demonstrate practical skills in Python, SQL, data engineering, business intelligence and analytics.\*

