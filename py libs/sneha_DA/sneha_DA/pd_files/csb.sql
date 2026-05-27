use csb;
select * from csb limit 20;

-- total revenue male and female customers
select gender, sum(purchase_amount) as revenue from csb
group by gender;

-- which customer used a discount but still spent more than avg purchase amount
select customer_id, purchase_amount
from csb
where discount_applied = 'Yes' and purchase_amount >= (select AVG(purchase_amount) from csb);

-- top 5 products with highest review rating
select item_purchased, round(AVG(review_rating),2) as "Average Product Rating"
from csb
group by item_purchased
order by avg(review_rating) desc
Limit 5;

-- compare average purchase amounts between standard and express shipping
select shipping_type, round(avg(purchase_amount),2) from csb where shipping_type in ('Standard','Express') group by shipping_type;

-- Q5. Do subscribed customers spend more? Compare average spend and total revenue
-- between subscribers and non-subscribers.
select subscription_status,
COUNT(customer_id) as total_customers,
ROUND(AVG(purchase_amount),2) as avg_spend,
ROUND(SUM(purchase_amount),2) as total_revenue
from csb
group by subscription_status
order by total_revenue, avg_spend desc;

-- Q6. Which 5 products have the highest percentage of purchases with discounts applied?
select item_purchased,
ROUND(100 * SUM(CASE WHEN discount_applied = 'Yes' THEN 1 ELSE 0 END)/COUNT(*),2) as discount_rate
from csb
group by item_purchased
order by discount_rate desc
limit 5;

-- Q7. Segment customers into New, Returning, and Loyal based on their total
-- number of previous purchases, and show the count of each segment.

with customer_type as (
	select customer_id, previous_purchases,
	CASE
	WHEN previous_purchases = 1 THEN 'New'
	WHEN previous_purchases BETWEEN 2 AND 10 THEN 'Returning'
	ELSE 'Loyal'
	END AS customer_segment
	from csb
)
select customer_id, customer_segment, count(previous_purchases) from customer_type;


-- Q8. What are the top 3 most purchased products within each category?
with item_counts as (
select category,
item_purchased,
COUNT(customer_id) as total_orders,
ROW_NUMBER() over(partition by category order by count(customer_id) DESC) as item_rank
from csb
group by category, item_purchased
)
select category,item_purchased,total_orders from item_counts where item_rank <= 3;

-- Q9. Are Customers who are repeat buyers also likely to subscribe?
 select count(customer_id) as repeat_buyers,subscription_status from csb 
 where previous_purchases > 5 group by subscription_status;
 
 
 -- Q.10 Revenue Contribution of each age group
 select sum(purchase_amount) as total_revenue, age from csb group by age order by total_revenue desc;
