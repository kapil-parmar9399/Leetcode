# Write your MySQL query statement below
select name ,bonus from bonus 
right join employee
ON bonus.empid=employee.empid
where bonus is null 
or bonus <1000;