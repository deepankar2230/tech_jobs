-- two types of comments in sql
-- 1.single line comment(--)
-- 2.multi line comment(/* */)

select * from sqlanalyst.students;

create table sqlanalyst.employes(employe_name varchar(20),salary int,location varchar(20)); 

select * from sqlanalyst.employes;

insert into sqlanalyst.employes(employe_name,salary,location)
values("suresh",25000,"hyd");

drop table sqlanalyst.employes;

truncate table sqlanalyst.employes;

select * from sqlanalyst.students;

select student_name,marks
from sqlanalyst.students;

update sqlanalyst.students
set marks=20
where student_name="kuldeep";


