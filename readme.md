Financial Transactions – EDA & FastAPI Project
📌 Project Overview

This project is an end-to-end analytical and engineering exercise based on a noisy, real-world financial transactions dataset.
The objective is to demonstrate how exploratory data analysis (EDA) informs data cleaning decisions, visual insights, and ultimately robust FastAPI endpoints with proper validation, logging, and error handling.

The dataset intentionally contains data quality issues such as missing values, invalid dates, inconsistent formats, outliers, and suspicious records to simulate production-like conditions.



📊 Jupyter Notebook (EDA & Visualization)

Covers:

-Dataset structure and data quality assessment

-Missing values, invalid values, duplicates, and type inconsistencies

-Justified data cleaning strategies

-Feature engineering (revenue, time features)

-Visualization-driven insights

🧠Key EDA-Driven Insights:

-Negative or zero prices and quantities are invalid and must be rejected

-Revenue is highly skewed, with a small number of transactions contributing disproportionately

-Product demand and revenue exhibit clear seasonal patterns

-Certain products dominate total revenue and quantity sold

-Extreme revenue values require percentile-based validation thresholds

📓 Running the Jupyter Notebook (EDA & Visualization):
1) Launch Jupyter Notebook
Execute All Cells

Run all cells top to bottom to:

Load raw transaction data

Perform EDA and data cleaning

Generate visualizations

Export cleaned data to:
data\cleaned_financial_dataset.csv

Then add this data in data folder of assignment.

🚀FastAPI Application:

The FastAPI service exposes analytics and transactional endpoints derived directly from EDA findings.

-API Design Principles Used

-RESTful endpoint structure

-Pydantic schemas for input/output validation

-Business-rule validation derived from EDA

-Proper HTTP status codes

-Defensive error handling


🔗 Available API Endpoints:

| Endpoint                                          | Description                                  |
| ------------------------------------------------- | -------------------------------------------- |
| `GET /health`                                     | Health check                                 |
| `GET /products`                                   | List unique products                         |
| `GET /products/{product_name}/stats`              | Product-level statistics                     |
| `GET /revenue/trend`                              | Revenue trends over time                     |
| `GET /products/top`                               | Top products by revenue or quantity          |
| `PUT /transactions/{transaction_id}`              | Update transaction with validation           |
| `POST /products/yearly-sales-visualization`       | Yearly revenue aggregation for visualization |



🛡️Validation & Business Rules:

-Validation rules are not arbitrary — they are derived from EDA and visualization insights:

-Quantity must be ≥ 1

-Price must be > 0

-Transaction date must be valid

-Payment methods are normalized

-Transaction status must belong to allowed states


⚙️ Setup Instructions:
1️⃣ Create a Virtual Environment:
python -m venv venv
source venv/bin/activate   # Windows: venv\Scripts\activate

2️⃣ Install Dependencies:
pip install -r requirements.txt

▶️ Run the FastAPI Application:
uvicorn app.main:app --reload

Swagger UI:
http://127.0.0.1:8000/docs


