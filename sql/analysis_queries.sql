-- 1. Executive KPIs
SELECT COUNT(DISTINCT order_id) AS orders, SUM(revenue) AS revenue,
       SUM(profit) AS profit,
       ROUND(100.0 * SUM(profit) / NULLIF(SUM(revenue), 0), 2) AS profit_margin_pct
FROM retail_sales;

-- 2. Monthly revenue and month-over-month growth
WITH monthly AS (
  SELECT DATE_TRUNC('month', order_date)::date AS month, SUM(revenue) AS revenue
  FROM retail_sales GROUP BY 1
)
SELECT month, revenue,
       LAG(revenue) OVER (ORDER BY month) AS previous_month_revenue,
       ROUND(100.0 * (revenue - LAG(revenue) OVER (ORDER BY month))
         / NULLIF(LAG(revenue) OVER (ORDER BY month), 0), 2) AS mom_growth_pct
FROM monthly ORDER BY month;

-- 3. Category profitability
SELECT category, SUM(revenue) AS revenue, SUM(profit) AS profit,
       ROUND(100.0 * SUM(profit) / NULLIF(SUM(revenue), 0), 2) AS margin_pct
FROM retail_sales GROUP BY category ORDER BY profit DESC;

-- 4. Regional ranking
SELECT region, SUM(revenue) AS revenue, SUM(profit) AS profit,
       RANK() OVER (ORDER BY SUM(profit) DESC) AS profit_rank
FROM retail_sales GROUP BY region ORDER BY profit_rank;

-- 5. Customer segment contribution
SELECT customer_segment, COUNT(DISTINCT order_id) AS orders,
       SUM(revenue) AS revenue, AVG(revenue) AS average_order_value
FROM retail_sales GROUP BY customer_segment ORDER BY revenue DESC;
