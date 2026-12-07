# Assignments: Pandas
Lessons: `11_python_libraries/02_pandas/` · Dataset: `datasets/house_prices.csv`

## 🟢 Easy
1. Load `house_prices.csv`. Print the first 5 rows, the shape and the column names.
2. Print how many missing values each column has.
3. Print the most expensive and the cheapest house.

## 🟡 Medium
4. Show only houses in the `city_center` with more than 3 bedrooms.
5. Fill missing numeric values with the median, and missing `location` with the most common value. Confirm there are no missing values left.
6. Add a column `price_per_sqft`. Which location has the highest average price per sq ft?

## 🔴 Challenging
7. Create an `age_group` column: `"new"` (0–5 years), `"medium"` (6–20), `"old"` (21+) — try `pd.cut`. Show average price per age group.
8. Group by `location` and `bedrooms`, show the count and mean price. Then make a pivot table (rows = location, columns = bedrooms).
9. Save the cleaned DataFrame (with new columns) to `house_prices_clean.csv`.

### 🤖 AI connection
These are the exact cleaning and feature-engineering steps done before training a price-prediction model.
