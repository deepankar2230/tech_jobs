SELECT * FROM sqlanalyst.employeedata;

select max(salary)
from sqlanalyst.employeedata;

select distinct salary
from sqlanalyst.employeedata
order by salary desc
limit 1 offset 1;

select max(salary) as second_highesstsalary
from sqlanalyst.employeedata
where salary < (
select max(salary) from sqlanalyst.employeedata
);

SELECT * FROM sqlanalyst.employeedata;

select distinct salary 
from sqlanalyst.employeedata 
order by salary desc 
limit 3;

select * from sqlanalyst.employeedata
where salary > any (
select salary from sqlanalyst.employeedata 
where dept_name = "hr"
);

select * from sqlanalyst.employeedata
where salary > all (
select salary from sqlanalyst.employeedata 
where dept_name = "hr"
);

select * from sqlanalyst.employeedata;

select * from sqlanalyst.employeedata
limit 5;

select * from sqlanalyst.employeedata
order by salary desc
limit 5;

select * from sqlanalyst.employeedata
order by joining_date
limit 5;

select * from sqlanalyst.employeedata
where employe_name like "%d";

select distinct dept_name from sqlanalyst.employeedata;

select employe_name,salary
from sqlanalyst.employeedata
order by salary desc;

select * from sqlanalyst.employeedata;

select dept_name, count(*)
from sqlanalyst.employeedata
group by dept_name;

select dept_name,count(dept_name) 
from sqlanalyst.employeedata 
group by dept_name;

select dept_name, avg(salary)
from sqlanalyst.employeedata
group by dept_name
having avg(salary)>30000;

select * from sqlanalyst.employeedata
where dept_name in ("hr","sales");

select * from sqlanalyst.employeedata
where dept_name not in ("hr","sales");

select * from sqlanalyst.employeedata
where salary is not null;

select * from sqlanalyst.employeedata
where salary is null;