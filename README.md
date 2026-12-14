
# Superstore Sales Analysis and Prediction

## Project Overview

This project focuses on analyzing Superstore sales data and predicting future sales using data analytics and machine learning techniques.

The project uses Python for data cleaning and exploratory data analysis, MySQL for data querying and business analysis, Power BI for interactive dashboard visualization, and Machine Learning algorithms for sales prediction.

The main objective is to identify sales trends, understand business performance, and generate useful insights to support data-driven decision-making.

## Project Objectives

- Analyze Superstore sales data to identify trends and patterns.
- Perform data cleaning and preprocessing using Python.
- Use SQL queries to extract meaningful business information.
- Build machine learning models to predict sales.
- Evaluate and compare model performance.
- Develop an interactive Power BI dashboard.
- Generate business insights to support better decision-making.

## Dataset Description

The project uses the Superstore Sales dataset containing 9,994 records and 21 columns.

The dataset includes information about:

- Order details
- Customer information
- Product categories and sub-categories
- Sales and quantity
- Discounts and profit
- Shipping and geographical details

### Key Features

| Feature | Description |
|---|---|
| Order Date | Date of customer order |
| Ship Date | Date of shipment |
| Category | Product category |
| Sub-Category | Product sub-category |
| Sales | Total sales amount |
| Quantity | Number of products sold |
| Discount | Discount applied |
| Profit | Profit generated |
| Region | Geographical sales region |

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Data analysis and preprocessing |
| Pandas | Data manipulation and cleaning |
| NumPy | Numerical operations |
| Matplotlib | Data visualization |
| Scikit-learn | Machine learning model development |
| MySQL | Database querying and analysis |
| Power BI | Interactive dashboard development |
| Jupyter Notebook | Python development environment |
| Visual Studio Code | Project documentation and file management |

## Project Workflow

The project follows these steps:

1. **Data Collection:** Obtain the Superstore sales dataset.
2. **Data Preprocessing:** Clean and prepare the dataset using Python.
3. **Exploratory Data Analysis:** Analyze sales, profit, and trends using Pandas and Matplotlib.
4. **SQL Analysis:** Perform business queries using MySQL.
5. **Feature Engineering:** Prepare relevant features for machine learning.
6. **Model Development:** Build Linear Regression and Random Forest models.
7. **Model Evaluation:** Compare models using MAE, RMSE, R² Score, and MAPE.
8. **Sales Prediction:** Generate future sales predictions.
9. **Dashboard Development:** Visualize business performance using Power BI.
10. **Business Insights:** Interpret results and provide recommendations.

## Exploratory Data Analysis (EDA)

Exploratory Data Analysis was performed using Python, Pandas, and Matplotlib to understand sales patterns and business performance.

The following analyses were performed:

- Monthly Sales Trend Analysis
- Category-wise Sales Analysis
- Category-wise Profit Analysis
- Sales Distribution Analysis
- Identification of sales patterns and trends

Data visualizations were created using Matplotlib to understand the relationships and patterns in the dataset.

## SQL Analysis

MySQL was used to perform structured queries and analyze business data.

The SQL analysis includes:

- Total sales and profit analysis.
- Category-wise sales analysis.
- Top 10 sales records.
- Aggregation using GROUP BY.
- Ranking using ROW_NUMBER().
- Data filtering and sorting.
- Business performance analysis.

These queries help extract meaningful information from the Superstore dataset.

## Machine Learning

Machine learning techniques were implemented to predict sales using historical Superstore data.

### Models Used

1. **Linear Regression**
   - Used to predict sales based on selected input features.

2. **Random Forest Regressor**
   - Used to capture complex patterns in the sales data.

### Model Evaluation Metrics

The models were evaluated using:

- Mean Absolute Error (MAE)
- Root Mean Squared Error (RMSE)
- R² Score
- Mean Absolute Percentage Error (MAPE)

Both models were compared to identify the better-performing model.

## Model Performance

The performance of Linear Regression and Random Forest models was evaluated using different metrics.

| Evaluation Metric | Linear Regression | Random Forest |
|---|---:|---:|
| MAE | 9,972.24 | 14,881.98 |
| RMSE | 14,552.74 | 20,061.65 |
| R² Score | 0.660 | 0.354 |
| MAPE | 13.71% | 19.22% |

### Best Performing Model

Linear Regression performed better than Random Forest across all four evaluation metrics.

It achieved lower prediction errors and a higher R² score on the test data.

## Power BI Dashboard

An interactive dashboard was developed using Microsoft Power BI to visualize Superstore sales performance.

The dashboard includes:

- Sales and Profit KPIs.
- Category-wise Sales Analysis.
- Category-wise Profit Analysis.
- Monthly Sales Trends.
- Interactive Year Filters.
- Data-driven visualizations.

The dashboard helps users explore business performance and identify important sales patterns.

![Power BI Dashboard](images/Dashboard.png)

## Business Insights and Recommendations

### Key Business Insights

- Technology is the highest-performing category in terms of sales and profit.
- Furniture generates comparatively lower profit despite having relatively high sales.
- Linear Regression performs better than Random Forest for the evaluated test data.
- Some observations show higher prediction errors, indicating scope for model improvement.

### Business Recommendations

- Focus on the Technology category to maintain its strong business performance.
- Analyze Furniture expenses, discounts, and pricing strategies to improve profitability.
- Use Linear Regression as the current preferred prediction model.
- Investigate high prediction error observations to identify factors affecting forecasting accuracy.
- Explore additional relevant features to improve future sales predictions.

## How to Run the Project

### 1. Clone the Repository

git clone <your-github-repository-url>

### 2. Install Required Libraries

pip install pandas numpy matplotlib scikit-learn jupyter

### 3. Run Python Analysis

- Open Jupyter Notebook.
- Open the project notebook.
- Execute the cells sequentially.

### 4. Run SQL Analysis

- Open MySQL.
- Import the cleaned dataset.
- Execute the SQL analysis queries.

### 5. View Power BI Dashboard

- Open the Power BI Desktop file.
- Refresh the dataset if required.
- Explore the interactive dashboard.

## Conclusion

This project demonstrates an end-to-end data analytics and sales prediction workflow using Python, MySQL, Machine Learning, and Power BI.

The analysis helps understand sales trends, category-wise performance, and profitability. Machine learning models were developed and evaluated to predict sales, with Linear Regression showing better performance than Random Forest on the test data.

The project provides useful business insights to support data-driven decision-making.

## Future Enhancements

- Improve prediction accuracy through feature engineering.
- Explore additional machine learning algorithms.
- Incorporate more business-related features.
- Develop advanced interactive dashboard visualizations.
- Explore automated sales forecasting.
