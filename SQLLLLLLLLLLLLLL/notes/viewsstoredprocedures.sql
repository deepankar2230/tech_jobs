SELECT * FROM sqlanalyst.students;

delimiter //
create procedure  sqlanalyst.my_first_procedure()
begin
select student_id,age,gender from sqlanalyst.students
where age > 30;
end //

call sqlanalyst.my_first_procedure();

create view sqlanalyst.my_first_view as
select * from sqlanalyst.students
where age > 30;
