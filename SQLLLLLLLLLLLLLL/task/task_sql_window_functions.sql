-- 1.	Find each customer’s latest and earliest order date using window functions.
SELECT  distinct customer_id,
min(order_date) over(partition by customer_id) Earliest_order, 
max(order_date) over(partition by customer_id) Latest_order
from python_sql.orders;

-- 2.	Show each order along with the previous and next order amounts for that customer.
select customer_id, order_id, order_amount,
lag(order_amount) over(partition by customer_id )as Prervious_order,
lead(order_amount) over(partition by customer_id ) as Next_order
from python_sql.orders;

-- 3.	Rank all orders by amount for each customer.
select customer_id, order_id, order_amount,
rank() over(partition by customer_id order by order_amount desc) as rank_o
from python_sql.orders;

-- 4.	Find the cumulative (running) total order amount for each customer ordered by date.
SELECT distinct customer_id,
SUM(ORDER_AMOUNT) OVER(PARTITION BY CUSTOMER_ID) AS TOTAL_AMOUNT
FROM python_sql.orders;

-- 5.	Display the percentage contribution of each order to the customer’s total spending.
select customer_id, order_id, order_amount,
sum(order_amount) over(partition by customer_id) as Total_amount,
order_amount * 100/sum(order_amount) over(partition by customer_id) as percentage_amount
FROM python_sql.orders;

-- 6.	Show the difference between each order and the average order amount for that customer.
select customer_id, order_id, order_amount,
avg(order_amount) over(partition by customer_id) Average_Order_amount,
order_amount - avg(order_amount) over(partition by customer_id) as Differences
from python_sql.orders;

-- 7.	Find each customer’s order rank within their city based on order amount.
select * from python_sql.customers;
select  c.customer_id, o.order_id, c.city, o.order_amount,
rank() over(partition by c.city order by o.order_amount desc) as city_rank
from python_sql.customers c
join python_sql.orders o
on c.customer_id= o.customer_id;

-- 8.	Show the top 3 most expensive orders per customer.
select customer_id, order_id, order_amount,
rank() over(partition by customer_id order by order_amount desc) as order_rank
from python_sql.orders;

-- 9.	Find customers whose latest order status is ‘Cancelled’.
select distinct customer_id, status,
max(order_date) over(partition by customer_id) as latest_order
from python_sql.orders
where status='cancelled';

-- 10.	Rank all cities by total revenue using window functions (no GROUP BY).
select distinct city,
total_revenue, 
dense_rank() over(order by total_revenue desc) as Rankk
from (
select c.city,
sum(o.order_amount) over(partition by c.city) as total_revenue
from python_sql.customers c
join python_sql.orders o
on c.customer_id= o.customer_id
) as a;

-- 11.	Show for each segment (SMB, Individual) the rank of customers by their total spend.
select c.customer_id, c.segment, sum(o.order_amount) as total_spend,
rank() over(partition by c.segment order by sum(o.order_amount) 
from python_sql.customers c
join python_sql.orders o
on c.customer_id= o.customer_id;

-- 12.	Display for each customer the gap (in days) between consecutive orders.


-- 13.	Find which customer has the highest average order value per segment using a window function.
select customer_id , order_amount,
avg(order_amount) over(partition by customer_id),
rank() over(order by avg(order_amount) over(partition by customer_id) desc)
from python_sql.orders;


-- 14.	Show running total of orders per month (based on order_date) for the entire company.


-- 15.	Find percentile rank of each order amount among all orders.
select percent_rank() over(order by order_amount),
customer_id, order_id, order_amount
from python_sql.orders;

-- 16.	Identify customers who are consistently in the top 10% of spenders by order amount.


-- 17.	Display for each city, the most recent 2 completed orders.


-- 18.	Compare each customer’s total spend with the overall company average.
select customer_id, order_id, order_amount, 
avg(order_amount) over() as company_average, 
sum(order_amount) over(partition by customer_id) customer_spent,
sum(order_amount) over(partition by customer_id) - avg(order_amount) over()  as difference
from python_sql.orders;

-- 19.	Show customer’s lifetime value (sum of orders) and how it ranks globally.
select customer_id,
sum(order_amount) over(partition by customer_id),
rank() over(order by sum(order_amount) over(partition by customer_id))
from python_sql.orders;
