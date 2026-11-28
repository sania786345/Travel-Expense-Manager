# Travel Expense Manager

A Python-based web application to record, manage, track, and analyze personal travel expenses using MySQL, Streamlit, and data analysis tools.

## Project Overview

Travel Expense Manager is designed to help individual travellers manage their travel expenses in one place. Users can record expenses for different destinations and categories, monitor their spending, view reports, and track their monthly budgets.

The application also includes a basic Machine Learning feature that estimates future monthly expenses using Linear Regression.

## Problem Statement

Managing travel expenses manually can be difficult. Travellers may forget transactions, struggle to calculate total spending, and find it difficult to understand their spending patterns across different destinations and categories.

This project provides a centralized application to simplify travel expense management and help users make better spending decisions.

## Solution

The application provides an interactive dashboard and expense management system where users can add, view, update, and delete expense records. It also provides visual reports, monthly budget tracking, expense prediction, and downloadable reports.

## Features

- Interactive expense dashboard
- Add new travel expenses
- View all expense records
- Update existing expense records
- Delete expense records
- Filter expenses by destination, category, and date
- Category-wise expense analysis
- Destination-wise expense analysis
- Monthly expense reports
- Interactive charts and visualizations
- Monthly budget tracking
- Monthly expense prediction using Linear Regression
- Download reports in CSV and Excel formats

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Main programming language and application logic |
| MySQL | Database management |
| Streamlit | Web application interface |
| MySQL Connector | Python-MySQL connectivity |
| Pandas | Data processing and analysis |
| NumPy | Numerical calculations |
| Plotly | Interactive data visualizations |
| Scikit-learn | Linear Regression prediction |
| OpenPyXL | Excel report export |

## Project Workflow

1. The user enters travel expense details through the Streamlit application.
2. Python receives and processes the input.
3. MySQL stores the expense and budget records.
4. SQL queries perform INSERT, SELECT, UPDATE, and DELETE operations.
5. Pandas and NumPy process the retrieved expense data.
6. Plotly displays category-wise, destination-wise, and monthly expense reports.
7. Scikit-learn Linear Regression estimates the next month's expenses using historical monthly data.
8. Users can monitor their monthly budget and download reports.

## Application Modules

**Dashboard:** Displays total expenses, number of transactions, destinations, and recent expense records.

**Add Expense:** Allows users to enter travel date, destination, category, amount, payment method, and description.

**View Expenses:** Displays stored records and provides filtering options.

**Update Expense:** Allows users to modify existing expense records.

**Delete Expense:** Allows users to remove selected expense records.

**Reports:** Provides category-wise, destination-wise, and monthly expense analysis with interactive charts and downloadable reports.

**Budget Prediction:** Uses Linear Regression to estimate future monthly expenses based on historical spending data.

**Budget Tracker:** Compares the user's planned monthly budget with actual expenses and displays the remaining budget or overspending.

## Database Structure

Database Name: `travel_expense_db`

**1. expenses**

Stores travel expense information:
- expense_id
- travel_date
- destination
- category
- amount
- payment_method
- description

**2. monthly_budgets**

Stores planned monthly budget information:
- budget_id
- budget_month
- budget_amount
- created_at

The SQL database setup script and sample records are available in the `database/` folder.

## Project Structure

```text
Travel-Expense-Manager/
│
├── app.py
├── database.py
├── requirements.txt
├── README.md
├── .gitignore
│
└── database/
    └── travel_expense_db.sql
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Open the project folder

```bash
cd Travel-Expense-Manager
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment (Windows)

```bash
venv\Scripts\activate
```

### 5. Install the required libraries

```bash
pip install -r requirements.txt
```

### 6. Set up the MySQL database

Open MySQL Workbench and execute the SQL script available at:

`database/travel_expense_db.sql`

### 7. Configure database connection

Configure your MySQL host, username, and password securely in the database connection settings. Do not publish database passwords or credentials.

### 8. Run the application

```bash
streamlit run app.py
```

The application will open in your web browser.

## Machine Learning

The project uses Linear Regression from Scikit-learn to estimate the next month's expenses. Historical monthly expense totals are processed and used to identify a basic spending trend. The prediction is an estimate and depends on the available historical data.

## My Contribution

I worked on database design, MySQL connectivity, Python application development, SQL CRUD operations, data processing, dashboard development, interactive visualizations, budget tracking, and machine learning-based expense prediction.

## Challenges Faced

- Establishing Python and MySQL connectivity.
- Implementing database CRUD operations.
- Handling and filtering expense records.
- Processing monthly expense data.
- Integrating Linear Regression for expense prediction.
- Displaying reports and visualizations correctly.

## Future Enhancements

- User authentication and login system.
- Multiple trip management.
- Advanced expense analytics.
- Improved prediction accuracy with more historical data.
- Cloud database integration.

## Author

Developed as a Python, MySQL, Data Analysis, and Machine Learning project.


