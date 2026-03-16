"""
Lab 2 — Data Pipeline: Retail Sales Analysis
Module 2 — Programming for AI & Data Science

Complete each function below. Remove the TODO: comments and pass statements
as you implement each function. Do not change the function signatures.
"""

import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt


# ─── Configuration ────────────────────────────────────────────────────────────

DATA_PATH = 'data/sales_records.csv'
OUTPUT_DIR = 'output'


# ─── Pipeline Functions ───────────────────────────────────────────────────────

def load_data(filepath):
    """Load sales records from a CSV file.

    Args:
        filepath (str): Path to the CSV file.

    Returns:
        pd.DataFrame: Raw sales records DataFrame.
    """
    df = pd.read_csv(filepath)
    print(f"Loaded {len(df)} records from {filepath}")
    return df
    pass


def clean_data(df):
    """Handle missing values and fix data types.

    - Fill missing 'quantity' values with the column median.
    - Fill missing 'unit_price' values with the column median.
    - Parse the 'date' column to datetime (use errors='coerce' to handle malformatted dates).
    - Print a progress message showing the record count after cleaning.

    Args:
        df (pd.DataFrame): Raw DataFrame from load_data().

    Returns:
        pd.DataFrame: Cleaned DataFrame (do not modify the input in place).
    """
    """Handle missing values and fix data types. Returns a cleaned DataFrame."""
    
    df = df.copy()

    # Fill missing values
    df['quantity'] = df['quantity'].fillna(df['quantity'].median())
    df['unit_price'] = df['unit_price'].fillna(df['unit_price'].median())

    # Convert date column
    df['date'] = pd.to_datetime(df['date'], errors='coerce')

    # Drop rows where both quantity and unit_price are missing
    df = df.dropna(subset=['quantity', 'unit_price'], how='all')

    print(f"Cleaned data: {len(df)} records")

    return df
    pass


def add_features(df):
    """Compute derived columns.

    - Add 'revenue' column: quantity * unit_price.
    - Add 'day_of_week' column: day name from the date column.

    Args:
        df (pd.DataFrame): Cleaned DataFrame from clean_data().

    Returns:
        pd.DataFrame: DataFrame with new columns added.
    """
    df = df.copy()

    df['revenue'] = df['quantity'] * df['unit_price']
    df['day_of_week'] = df['date'].dt.day_name()

    return df
    pass


def generate_summary(df):
    """Compute summary statistics.

    Args:
        df (pd.DataFrame): Enriched DataFrame from add_features().

    Returns:
        dict: Summary with keys:
            - 'total_revenue': total revenue (sum)
            - 'avg_order_value': average order value (mean)
            - 'top_category': product category with highest total revenue
            - 'record_count': number of records in df
    """

    total_revenue = df['revenue'].sum()
    avg_order_value = df['revenue'].mean()
    top_category = df.groupby('product_category')['revenue'].sum().idxmax()
    record_count = len(df)

    summary = {
        "total_revenue": total_revenue,
        "avg_order_value": avg_order_value,
        "top_category": top_category,
        "record_count": record_count
    }

    return summary
    pass


def create_visualizations(df, output_dir=OUTPUT_DIR):
    """Create and save 3 charts as PNG files.

    Charts to create:
    1. Bar chart: total revenue by product category
    2. Line chart: daily revenue trend (aggregate revenue by date)
    3. Horizontal bar chart: average order value by payment method

    Save each chart as a PNG using fig.savefig().
    Do NOT use plt.show() — it blocks execution in pipeline scripts.
    Close each figure with plt.close(fig) after saving.

    Args:
        df (pd.DataFrame): Enriched DataFrame from add_features().
        output_dir (str): Directory to save PNG files (create if needed).
    """
    """Create and save 3 charts to output_dir."""

    os.makedirs(output_dir, exist_ok=True)

    # Chart 1: Revenue by Category
    revenue_by_category = df.groupby('product_category')['revenue'].sum()

    fig, ax = plt.subplots()
    revenue_by_category.plot(kind='bar', ax=ax)
    ax.set_title("Revenue by Product Category")
    ax.set_ylabel("Revenue")
    fig.savefig(f"{output_dir}/revenue_by_category.png", dpi=150, bbox_inches='tight')
    plt.close(fig)

    # Chart 2: Daily Revenue Trend
    daily_revenue = df.groupby('date')['revenue'].sum()

    fig, ax = plt.subplots()
    daily_revenue.plot(kind='line', ax=ax)
    ax.set_title("Daily Revenue Trend")
    ax.set_ylabel("Revenue")
    fig.savefig(f"{output_dir}/daily_revenue_trend.png", dpi=150, bbox_inches='tight')
    plt.close(fig)

    # Chart 3: Average Order by Payment Method
    avg_order = df.groupby('payment_method')['revenue'].mean()

    fig, ax = plt.subplots()
    avg_order.plot(kind='barh', ax=ax)
    ax.set_title("Average Order Value by Payment Method")
    ax.set_xlabel("Average Revenue")
    fig.savefig(f"{output_dir}/avg_order_by_payment.png", dpi=150, bbox_inches='tight')
    plt.close(fig)

    pass


def main():
    """Run the full data pipeline end-to-end."""
    # TODO: Call load_data(DATA_PATH)
    # TODO: Call clean_data(df)
    # TODO: Call add_features(df)
    # TODO: Call generate_summary(df) and print the results
    # TODO: Call create_visualizations(df)
    # TODO: Print "Pipeline complete."
    pass

def main():
    """Run the full pipeline end-to-end."""

    df = load_data("data/sales_records.csv")

    cleaned = clean_data(df)

    enriched = add_features(cleaned)

    summary = generate_summary(enriched)

    print("\n=== Summary ===")
    print(f"Total Revenue: {summary['total_revenue']}")
    print(f"Average Order Value: {summary['avg_order_value']}")
    print(f"Top Category: {summary['top_category']}")
    print(f"Record Count: {summary['record_count']}")

    create_visualizations(enriched)

    print("Pipeline complete.")

if __name__ == "__main__":
    main()