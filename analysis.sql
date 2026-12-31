-- One product per order. Full returns restore inventory but incur reverse freight.
-- All source amounts in cents, fee is 2.9% + 30 cents on the original payment.
CREATE VIEW economics AS
WITH priced AS (
 SELECT o.id,substr(placed,1,7) month,category,channel,discount,price gross,
 price*discount/100 markdown,shipping+coalesce(r.cost,0) logistics,
 CASE WHEN r.id IS NULL THEN p.cost ELSE 0 END cogs, r.id IS NOT NULL returned
 FROM orders o JOIN products p USING(sku) LEFT JOIN returns r ON r.id=o.id
), adjusted AS (
 SELECT *, (gross-markdown)*returned refunds,(gross-markdown)*(1-returned) net,
 round((gross-markdown)*0.029)+30 fees FROM priced
)
SELECT *,net-cogs-logistics-fees contribution FROM adjusted;

CREATE VIEW portfolio AS
SELECT month,category,channel,discount,count(*) orders,sum(returned) returns,
 sum(gross)/100.0 gross,sum(markdown)/100.0 markdown,sum(refunds)/100.0 refunds,
 sum(net)/100.0 net,sum(cogs)/100.0 cogs,sum(logistics)/100.0 logistics,
 sum(fees)/100.0 fees,sum(contribution)/100.0 contribution
FROM economics GROUP BY month,category,channel,discount;

-- Rank promotions within category using weighted contribution per order.
WITH bands AS (
 SELECT category,discount,sum(orders) volume,
 round(sum(contribution)/sum(orders),2) per_order,
 round(100*sum(contribution)/nullif(sum(net),0),2) margin_pct,
 round(100.0*sum(returns)/sum(orders),2) return_pct
 FROM portfolio GROUP BY category,discount
)
SELECT *,dense_rank() OVER(PARTITION BY category ORDER BY per_order DESC) AS position,
 round(per_order-max(CASE WHEN discount=0 THEN per_order END)
 OVER(PARTITION BY category),2) gap_vs_full_price
FROM bands ORDER BY category,position;

WITH monthly AS (
 SELECT month,sum(net) sales,sum(contribution) profit FROM portfolio GROUP BY month
)
SELECT month,round(sales,2) sales,round(profit,2) contribution,
 round(100*(profit/nullif(lag(profit) OVER(ORDER BY month),0)-1),2) mom_change_pct
FROM monthly ORDER BY month;
