# Write your MySQL query statement below
select unique_id ,name  from employeeUNI 
right join employees 
ON employeeuni.id = employees.id;