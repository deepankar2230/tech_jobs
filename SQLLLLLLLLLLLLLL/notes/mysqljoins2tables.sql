SELECT * FROM sqlanalyst.`employestable-1`;

SELECT * FROM sqlanalyst.`employestable-2`;

select e1.emp_name,e1.empid,e2.`2024`
from sqlanalyst.`employestable-1` as e1
inner join sqlanalyst.`employestable-2` as e2
on e1.emp_name = e2.emp_name;

select e1.emp_name,e1.empid,e2.`2024`
from sqlanalyst.`employestable-1` as e1
left join sqlanalyst.`employestable-2` as e2
on e1.empid = e2.empid;


select e1.emp_name,e1.empid,e2.`2024`
from sqlanalyst.`employestable-1` as e1
right join sqlanalyst.`employestable-2` as e2
on e1.emp_name = e2.emp_name;


select e1.emp_name,e1.empid,e2.`2024`
from sqlanalyst.`employestable-1` as e1
cross join sqlanalyst.`employestable-2` as e2
on e1.emp_name = e2.emp_name;

select a.emp_name,b.emp_name,a.empid
from sqlanalyst.`employestable-2` as a
join sqlanalyst.`employestable-2` as b
on a.empid=b.empid and a.emp_name != b.emp_name;