-- =========================
-- 1. CUSTOMERS TABLE
-- =========================

DROP TABLE IF EXISTS customers;

CREATE TABLE customers (
    customer_id INTEGER PRIMARY KEY,
    name TEXT,
    city TEXT
);

-- =========================
-- 2. PRODUCTS TABLE
-- =========================
DROP TABLE IF EXISTS products;

CREATE TABLE products (
    product_id INTEGER PRIMARY KEY,
    product_name TEXT,
    price INTEGER
);

-- =========================
-- 3. ORDERS TABLE
-- =========================
DROP TABLE IF EXISTS orders;

CREATE TABLE orders (
    order_id INTEGER PRIMARY KEY,
    customer_id INTEGER,
    product_id INTEGER,
    quantity INTEGER,
    order_date DATE,
    FOREIGN KEY (customer_id) REFERENCES customers(customer_id),
    FOREIGN KEY (product_id) REFERENCES products(product_id)
);

-- =========================
-- 4. SALES TABLE (FINAL TABLE)
-- =========================
DROP TABLE IF EXISTS sales;

CREATE TABLE sales (
    order_id INTEGER,
    customer_id INTEGER,
    name TEXT,
    city TEXT,
    product_id INTEGER,
    product_name TEXT,
    price INTEGER,
    quantity INTEGER,
    total_price INTEGER,
    order_date DATE
);



INSERT INTO sales
SELECT 
    o.order_id,
    c.customer_id,
    c.name,
    c.city,
    p.product_id,
    p.product_name,
    p.price,
    o.quantity,
    (o.quantity * p.price) AS total_price,
    o.order_date
FROM orders o
JOIN customers c ON o.customer_id = c.customer_id
JOIN products p ON o.product_id = p.product_id
WHERE o.order_id NOT IN (SELECT order_id FROM sales);
-- =========================
-- 7. ANALYTICAL QUERIES
-- =========================

-- Total Revenue
SELECT SUM(total_price) AS total_revenue FROM sales;

-- Top Customers
SELECT name, SUM(total_price) AS revenue
FROM sales
GROUP BY name
ORDER BY revenue DESC;

-- Top Products
SELECT product_name, SUM(quantity) AS total_sold
FROM sales
GROUP BY product_name
ORDER BY total_sold DESC;

-- Sales by City
SELECT city, SUM(total_price) AS revenue
FROM sales
GROUP BY city;

-- =========================
-- 8. VIEW (FOR REPORTING)
-- =========================

CREATE VIEW sales_summary AS
SELECT name, SUM(total_price) AS total_revenue
FROM sales
GROUP BY name;

-- =========================
-- 8. VIEW (FOR REPORTING)
-- =========================

DROP VIEW IF EXISTS sales_summary;

CREATE VIEW sales_summary AS
SELECT name, SUM(total_price) AS total_revenue
FROM sales
GROUP BY name;