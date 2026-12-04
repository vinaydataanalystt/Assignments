# Power BI Dashboard Build Guide (`.pbix` Submission)

Because `.pbix` is a proprietary Microsoft Power BI Desktop file format, follow these quick steps (~10 minutes) in **Power BI Desktop** to save your final `Sales_Analytics_Dashboard.pbix` and upload it to `04_Power_BI/` on GitHub:

1. **Import Dataset**
   - Open **Power BI Desktop** → **Home** → **Get Data** → **Text/CSV**.
   - Select `sales_dataset.csv` from this folder and click **Load**.
2. **Add Calculated Column & DAX Measures**
   - Open `dax_measures.dax` from this folder.
   - Click **New Column** and paste `Gross_Revenue`.
   - Click **New Measure** for each measure (`Total Sales`, `Total Profit`, `Total Quantity`, `Average Sales`, `Number of Orders`, `Profit Margin %`, `Delhi Sales`, `Electronics Sales`, `Delhi Electronics Sales`).
   - Format currency measures as **₹ Indian Rupee** and `Profit Margin %` as **Percentage**.
3. **Build the 1-Page Executive Dashboard**
   - **Top Row (4 KPI Cards):** `Total Sales`, `Total Profit`, `Number of Orders`, `Profit Margin %`.
   - **Left Visual (Clustered Bar Chart):** `City` on Y-axis, `Total Sales` on X-axis.
   - **Right Visual (Donut / Column Chart):** `Category` vs. `Total Sales`.
   - **Bottom Left (Line Chart):** `Order_Date` (Month) vs. `Total Sales`.
   - **Bottom Right (Table Visual):** `City`, `Total Sales`, `Delhi Sales`, `Electronics Sales`, `Delhi Electronics Sales`.
   - **Slicers (Top or Left Panel):** Add Slicers for `City` and `Category` to demonstrate dynamic filtering vs. `CALCULATE` fixed-filter measures.
4. **Save & Push to GitHub**
   - Press `Ctrl + S` and save as `Sales_Analytics_Dashboard.pbix` inside `04_Power_BI/`.
   - Upload `Sales_Analytics_Dashboard.pbix` alongside `sales_dataset.csv` and `dax_measures.dax` to your GitHub repo.
