import pandas as pd
import numpy as np
from fastapi import FastAPI
from schemas import ProductStatsResponse
from fastapi import HTTPException
from schemas import TransactionUpdate
from validations import (
    validate_quantity,
    validate_price,
    validate_transaction_status,
    validate_revenue_outlier,
    normalize_payment_method
)


logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(name)s | %(message)s"
)
logger = logging.getLogger("financial-api")


financial_data_clean = pd.read_csv("data/cleaned_financial_dataset.csv", parse_dates=["Transaction_Date"])

app = FastAPI()

@app.get("/")
def root():
    logger.info("Root endpoint accessed")
    return {
        "message": "Financial Transactions API is running",
        "docs": "/docs",
        "health": "/health"
    }



@app.get("/health")
def health_check():
    logger.info("Health check requested")
    return {"status": "ok"}


@app.get("/products")
def get_products():
    logger.info("Fetching product list")
    products = sorted(financial_data_clean["Product_Name"].unique().tolist())
    return {"products": products}


@app.get("/products/{product_name}/stats", response_model=ProductStatsResponse)
def product_stats(product_name: str):
    logger.info(f"Fetching stats for product: {product_name}")

    product_df = financial_data_clean [financial_data_clean ["Product_Name"] == product_name]

    if product_df.empty:
        logger.warning(f"Product not found: {product_name}")
        raise HTTPException(status_code=404, detail="Product not found")
    logger.info(f"Product stats calculated for {product_name}")
    response = ProductStatsResponse(
        product_name=product_name,
        total_revenue=product_df["Revenue"].sum(),
        average_price=product_df["Price"].mean(),
        total_quantity_sold=int(product_df["Quantity"].sum()),
        transaction_count=len(product_df)
    )

    return response

@app.get("/revenue/trend")
def revenue_trend(granularity: str = "month"):
    logger.info(f"Revenue trend requested with granularity: {granularity}")
    if granularity == "day":
        group_key = financial_data_clean["Transaction_Date"].dt.date
    elif granularity == "month":
        group_key = financial_data_clean["Transaction_Date"].dt.to_period("M")
    elif granularity == "year":
        group_key = financial_data_clean["Transaction_Date"].dt.year
    else:
        logger.warning(f"Invalid granularity provided: {granularity}")
        raise HTTPException(status_code=400, detail="Invalid granularity")

    trend = financial_data_clean.groupby(group_key)["Revenue"].sum()
    logger.info("Revenue trend calculated successfully")

    return trend.reset_index().to_dict(orient="records")

@app.get("/products/top")
def top_products(metric: str = "revenue", limit: int = 5):
    logger.info(f"Top products requested | metric={metric}, limit={limit}")
    if metric == "revenue":
        grouped = financial_data_clean.groupby("Product_Name")["Revenue"].sum()
    elif metric == "quantity":
        grouped = financial_data_clean.groupby("Product_Name")["Quantity"].sum()
    else:
        logger.warning(f"Invalid metric requested: {metric}")
        raise HTTPException(status_code=400, detail="Invalid metric")

    top = grouped.sort_values(ascending=False).head(limit)

    return top.reset_index().to_dict(orient="records")


@app.put("/transactions/{transaction_id}")
def update_transaction(transaction_id: str, update: TransactionUpdate):
    logger.info(f"Update request received for transaction: {transaction_id}")

    idx = financial_data_clean[financial_data_clean["Transaction_ID"] == transaction_id].index

    if idx.empty:
        logger.warning(f"Transaction not found: {transaction_id}")
        raise HTTPException(status_code=404, detail="Transaction not found")

    validate_quantity(update.quantity)
    validate_price(update.price)
    validate_transaction_status(update.transaction_status)

    validate_revenue_outlier(
        update.price,
        update.quantity,
        financial_data_clean["Revenue"]
    )

    financial_data_clean.loc[idx, "Quantity"] = update.quantity
    financial_data_clean.loc[idx, "Price"] = update.price
    financial_data_clean.loc[idx, "Payment_Method"] = normalize_payment_method(update.payment_method)
    financial_data_clean.loc[idx, "Transaction_Status"] = update.transaction_status

    return {"message": "Transaction updated successfully"}

@app.post("/products/yearly-sales-visualization")
def yearly_sales_visualization():
    logger.info("Yearly sales visualization requested")
    yearly = (
        financial_data_clean
        .groupby(financial_data_clean["Transaction_Date"].dt.year)["Revenue"]
        .sum()
        .reset_index()
    )
    logger.info("Yearly sales data prepared successfully")


    return {
        "data": yearly.to_dict(orient="records"),
        "recommended_chart": "bar"
    }






