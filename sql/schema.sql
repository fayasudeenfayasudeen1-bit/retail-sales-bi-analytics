-- PostgreSQL table for the generated retail dataset.
CREATE TABLE IF NOT EXISTS retail_sales (
    order_id TEXT PRIMARY KEY,
    order_date DATE NOT NULL,
    region TEXT NOT NULL,
    category TEXT NOT NULL,
    product_id TEXT NOT NULL,
    customer_segment TEXT NOT NULL,
    quantity INTEGER NOT NULL CHECK (quantity > 0),
    unit_price NUMERIC(12,2) NOT NULL CHECK (unit_price >= 0),
    discount_pct NUMERIC(5,2) NOT NULL CHECK (discount_pct BETWEEN 0 AND 1),
    unit_cost NUMERIC(12,2) NOT NULL CHECK (unit_cost >= 0),
    revenue NUMERIC(14,2) NOT NULL,
    cost NUMERIC(14,2) NOT NULL,
    profit NUMERIC(14,2) NOT NULL
);
CREATE INDEX IF NOT EXISTS idx_retail_sales_date ON retail_sales(order_date);
CREATE INDEX IF NOT EXISTS idx_retail_sales_region_category ON retail_sales(region, category);
