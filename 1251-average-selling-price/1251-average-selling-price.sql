# Write your MySQL query statement below
select p.product_id ,
    round(ifnull(sum(p.price * u.units)/sum(u.units),0),2) as average_price
    from prices p
    left join UnitsSold u
    ON p.product_id =u.product_id
    AND u.purchase_date BETWEEN p.start_date AND p.end_date
GROUP BY p.product_id;