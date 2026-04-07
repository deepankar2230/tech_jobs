SELECT * FROM sqlanalyst.employeedata;

-- window functions
-- 1.row_number

select employe_name,dept_name,salary,
row_number() over( order by salary desc) as rownumber
from sqlanalyst.employeedata;

select employe_name,dept_name,salary,
rank() over(partition by dept_name order by salary desc) as rnk
from sqlanalyst.employeedata;

select employe_name,dept_name,salary,
dense_rank() over(partition by dept_name order by salary desc) as rnk
from sqlanalyst.employeedata;

select sum(salary)
from sqlanalyst.employeedata;

select employe_name,salary,
sum(salary) over() as total_salary
from sqlanalyst.employeedata;


select employe_name,salary,
avg(salary) over() as avg_salary
from sqlanalyst.employeedata;

select employe_name,salary,
lag(salary,1) over(order by salary ) as pre_salary
from sqlanalyst.employeedata;

select employe_name,salary,
lead(salary,1) over(order by salary ) as next_salary
from sqlanalyst.employeedata;

-- row_numer-----12345
-- rank---------113
-- dense_rank---112

