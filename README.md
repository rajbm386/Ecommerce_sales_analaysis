# E-Commerce Sales Analysis

## Project Overview

This project analyzes e-commerce sales data to understand revenue, profitability, order trends, product performance, and category performance. It uses Python for data cleaning, merging, analysis, and visualization.

## Dataset

The project uses the following datasets:

- `orders.csv`
- `customers.csv`
- `order_items.csv`
- `products.csv`

The datasets were cleaned and merged to create the final analysis dataset.

## Data Cleaning

The following cleaning steps were performed:

- Removed 38 duplicate order records.
- Filled 199 missing unit prices using the corresponding product list price.
- Standardized order status and payment method values.
- Standardized customer acquisition channels and states.
- Standardized product category names.
- Replaced missing discount codes with `NONE`.
- Created revenue values using quantity, unit price, and discount amount.
- Filtered completed orders for revenue and profit analysis.

## Key Performance Indicators

- **Total Revenue:** $1,881,275.08
- **Total Completed Orders:** 8,456
- **Average Order Value:** $222.48
- **Total Profit:** $925,249.06
- **Profit Margin:** 49.18%
- **2024 Revenue:** $850,786.45
- **2025 Revenue:** $1,030,488.63
- **Year-over-Year Revenue Growth:** 21.12%

## Analysis Performed

- Monthly revenue trend
- Yearly revenue comparison
- Revenue by product category
- Relationship between quantity and revenue
- Total sales, profit, and average order value
- Identification of missing values and duplicate records
- Product and category performance

## Visualizations

The project includes the following visualizations:

- Monthly Revenue Trend
- Revenue by Product Category
- Relationship Between Quantity and Revenue

## Files

- `Ecommerce_sales_Analysis.py` - Main Python analysis script
- `cleaned_orders.csv` - Cleaned and merged order data
- `cleaned_products.csv` - Cleaned product data
- `monthly_revenue.csv` - Monthly revenue totals
- `yearly_revenue.csv` - Yearly revenue totals
- `monthly revenue trend.png` - Monthly revenue chart
- `products reveunue by catagory.png` - Category revenue chart
- `Quantity vs Revenue.png` - Quantity and revenue scatter chart

## Recommendations

- Maintain the current sales strategy because revenue grew by 21.12% from 2024 to 2025.
- Increase inventory, promotions, and marketing activity during high-performing sales periods.
- Use November 2025 performance as a benchmark for future holiday and seasonal campaigns.
- Focus marketing campaigns on high-performing product categories.
- Increase the visibility of strong-selling products on the website.
- Review low-performing products and categories for bundle offers, discounts, or removal.
- Offer targeted promotions for larger basket sizes.
- Monitor discount usage carefully to maintain the profit margin.
- Introduce repeat-purchase offers and loyalty programs to improve customer retention.
- Use personalized product recommendations to encourage additional purchases.

## Tools and Technologies

- Python
- Pandas
- Matplotlib
- CSV data files

