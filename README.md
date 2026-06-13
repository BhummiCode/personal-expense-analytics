# Personal Expense Analytics

## Intern Details
| Field | Details |
|---|---|
| **Intern ID** | CITS4035 |
| **Full Name** | Bhumi Bhumi |
| **No. of Weeks** | 4 Weeks |
| **Project Name** | Personal Expense Analytics |
| **Domain** | Data Analytics |

## Project Scope
This project analyzes personal monthly expenses to uncover spending patterns, track category-wise costs, and understand payment behavior using Python data analysis and visualization tools.

## Objectives
- Perform data cleaning on expense records
- Visualize category-wise spending
- Analyze monthly spending trends
- Examine payment method preferences

## Dataset
- **Source:** Dummy dataset (`expenses.csv`)
- **Records:** 46 transactions
- **Period:** January 2024 – April 2024
- **Columns:** Date, Category, Description, Amount, Payment_Method

## Tools & Libraries
- Python 3.x
- Pandas — data manipulation
- Matplotlib — visualization

## Key Insights
- **Food** is the highest spending category
- **UPI** is the most preferred payment method
- Monthly spending shows slight variation across months

## Project Structure
```
personal-expense-analytics/
├── README.md
├── expenses.csv
├── expense_analysis.py
└── screenshots/
    ├── 01_category_pie.png
    ├── 02_monthly_trend.png
    ├── 03_top5_categories.png
    └── 04_payment_methods.png
```

## How to Run
```bash
pip install pandas matplotlib
python expense_analysis.py
```
