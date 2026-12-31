CREATE TABLE customers (customer_id VARCHAR(20) PRIMARY KEY);
CREATE TABLE products (product_id VARCHAR(20) PRIMARY KEY, product_name VARCHAR(100), category VARCHAR(50));
CREATE TABLE orders (
  order_id VARCHAR(20) PRIMARY KEY, order_date DATE, customer_id VARCHAR(20),
  product_id VARCHAR(20), quantity INT, unit_price DECIMAL(10,2),
  unit_cost DECIMAL(10,2), payment_status VARCHAR(20),
  FOREIGN KEY (customer_id) REFERENCES customers(customer_id),
  FOREIGN KEY (product_id) REFERENCES products(product_id)
);
-- Load distinct customer/product records before loading orders.
