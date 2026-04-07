-- 1.	show customer_name & order_amount for only those customers who have orders
select c.customer_name, o.order_amount
from customers as c
inner join orders as o
on c.customer_id = o.customer_id;

-- 2.	show all customers even if they don’t have orders yet, and show order amount if exists
select c.*, o.status
from customers as c
left join orders as o
on c.customer_id = o.customer_id ;

-- 3.	show orders where customer is not available in customer table
select o.*
from orders as o
left join customers as c
on c.customer_id = o.customer_id ;

-- 4.	find how many orders each 
select c.customer_id, c.customer_name, count(o.order_id) orders
from python_sql.customers c
left join python_sql.orders o
on c.customer_id=o.customer_id
group by c.customer_id, c.customer_name;

-- 5.	find total order amount of each customer 
select c.customer_id, sum(o.order_amount)
from customers as c
left join orders as o
on c.customer_id = o.customer_id 
group by customer_id;

-- 6.	show customers who never placed any single order 
select *
from customers as c
left join orders as o
on c.customer_id = o.customer_id 
where o.customer_id is null;

-- 7.	show top 5 customers with highest total revenue
select c.customer_id, sum(o.order_amount) as total_revenue
from customers c join orders o
on c.customer_id = o.customer_id
group by c.customer_id 
order by total_revenue desc
limit 5;

-- 8.	show latest order date of each customer
select c.customer_id, c.customer_name, max(str_to_date(o.order_date, '%d-%m-%Y')) as latest_orders
from python_sql.customers c
join python_sql.orders o
on c.customer_id=o.customer_id
group by c.customer_id, c.customer_name
order by c.customer_id;

-- 9.	find average order amount by city
select c.city, avg(o.order_amount) avg_amount
from python_sql.customers c
join python_sql.orders o
on c.customer_id=o.customer_id
group by c.city;

-- 10.	show customers who placed orders in multiple cities (based on orders city if available later)
select c.customer_id , count( c.city)
from python_sql.customers c
join python_sql.orders o
group by c.customer_id;

-- 11.	show customer names and their orders(only customers who made orders)
select c.customer_id, c.customer_name, o.order_id, o.order_amount, o.order_date
from python_sql.customers c
join python_sql.orders o
on c.customer_id=o.customer_id
order by c.customer_id;

-- 12.	show all customers even if they have not placed any order yet
select *
from python_sql.customers c
left join python_sql.orders o
on c.customer_id=o.customer_id;

-- 13.	show orders with customer names
select c.customer_id, c.customer_name, o.order_id, o.order_amount, o.order_date
from python_sql.customers c
join python_sql.orders o
on c.customer_id=o.customer_id;

-- 14.	find in which city customer placed the order (city column is in customers table)
select c.customer_id, c.customer_name, c.city, o.order_id, o.order_amount, o.order_date
from python_sql.customers c
join python_sql.orders o
on c.customer_id=o.customer_id
order  by c.customer_id; 

-- 15.	count how many orders each customer made
select c.customer_id, c.customer_name, count(o.order_id) number_of_orders
from python_sql.customers c
join python_sql.orders o
on c.customer_id=o.customer_id
group by c.customer_id, c.customer_name
order  by c.customer_id; 

-- 16.	show customers who don’t have any orders
select c.customer_id, c.customer_name, o.order_id
from python_sql.customers c
left join python_sql.orders o
on c.customer_id=o.customer_id
where o.order_id is null;

-- 17.	show customers who have more than 2 orders
select c.customer_id, c.customer_name, count(o.order_id) total_orders
from python_sql.customers c
join python_sql.orders o
on c.customer_id=o.customer_id
group by c.customer_id, c.customer_name
having total_orders > 2
order by c.customer_id;

-- 18.	show customers and their latest order date
select c.customer_id, c.customer_name, max(str_to_date(o.order_date, '%d-%m-%Y')) as latest_orders
from python_sql.customers c
join python_sql.orders o
on c.customer_id=o.customer_id
group by c.customer_id, c.customer_name
order by c.customer_id;


-- 19.	show total revenue from each city
select c.city, sum(o.order_amount) as total_revenue
from python_sql.customers c
join python_sql.orders o
on c.customer_id=o.customer_id
group by c.city;

-- 20.	show how many customers are in each segment (Enterprise / SMB / Individual)
select segment, count(*)
from customers
group by segment;

-- 21.	show how many orders are completed status only Completed
select count(*) as completed_orders
from orders
where status='completed';

-- 22.	show customers who placed orders in 2024
select customer_id, order_id, order_amount, str_to_date(order_date, '%d-%m-%Y') as order_date, status
from python_sql.orders
where order_date like '%-%-2024';

-- 23.	find highest order amount of each customer
select c.customer_id, c.customer_name, max(o.order_amount) highest_order
from python_sql.customers c
join python_sql.orders o
on c.customer_id=o.customer_id
group by c.customer_id, c.customer_name
order by c.customer_id;

-- 24.	show customers who joined (signup_date) after 2023-01-01
select customer_id, customer_name, city, segment, str_to_date(signup_date, '%Y-%m-%d') as signun_date
from python_sql.customers
where signup_date > '2023-01-01';

-- 25.	show customers and order amounts sorted by order_amount descending
select c.customer_id, c.customer_name, o.order_amount
from python_sql.customers c
join python_sql.orders o
on c.customer_id=o.customer_id
order by o.order_amount desc;

-- 26.	customer placed (customer_name + count of orders)
select c.customer_name, count(o.order_id) total_orders
from python_sql.customers c
join python_sql.orders o
on c.customer_id=o.customer_id
group by c.customer_name
order by c.customer_name ;

