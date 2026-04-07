SELECT * FROM sqlanalyst.employeedata;

select employe_name,dept_name
from sqlanalyst.employeedata;

select employe_name,dept_name
from sqlanalyst.employeedata
where dept_name="HR";

update sqlanalyst.employeedata
set dept_name="sales"
where employe_id=5;

delete from sqlanalyst.employeedata
where employe_id=1;

SELECT * FROM sqlanalyst.employeedata;

select sum(salary)
from sqlanalyst.employeedata;

select avg(salary)
from sqlanalyst.employeedata
where dept_name="sales";

select sum(salary)
from sqlanalyst.employeedata
where dept_name="sales";

select max(salary)
from sqlanalyst.employeedata
where dept_name="sales";

select min(salary)
from sqlanalyst.employeedata
where dept_name="sales";

select employe_name,salary
from sqlanalyst.employeedata
order by salary desc;