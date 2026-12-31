# BusinessPulse
Business performance analytics prototype built with Python, Streamlit, Pandas and Plotly.

## Run
1. Install Python 3.10+.
2. Open a terminal in this folder.
3. Run `pip install -r requirements.txt`
4. Run `streamlit run app.py`

## Included
- `data.csv`: simulated e-commerce order records.
- `app.py`: KPI cards, revenue trends, product analysis, payment-status view and simple customer grouping.
- `schema.sql`: starter relational schema.

## Important data note
All records and product costs in `data.csv` are simulated for demonstration. Do not describe the results as findings from a real company. This is a prototype, not a production financial risk or forecasting system.

## Next improvements
Connect PostgreSQL/MySQL, add tested forecasting, invoice ageing with a separately labelled sample invoice table, and publish a Power BI report.
