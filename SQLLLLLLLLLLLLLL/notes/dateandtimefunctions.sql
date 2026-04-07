-- 1.current date and time functions
select now();
select current_timestamp();
select localtime();
select localtimestamp();
select current_date();
select curtime();
-- 2.date extraction functions
select year("2025-11-17");
select month("2025-11-17");
select day("2025-11-17");
select quarter("2025-11-17");

select * from sqlanalyst.employeedata;

select employe_name,joining_date,
year(str_to_date(joining_date,"%d-%m-%Y")) as year_extraction
from sqlanalyst.employeedata;

select week("2025-11-17");
select weekofyear("2025-11-17");
select dayofweek("2025-11-17");
select dayofmonth("2025-11-17");
select dayofyear("2025-11-17");
select hour("2025-11-17 10:54:00");
select minute("2025-11-17 10:54:00");
select dayname("2025-11-17");
select monthname("2025-11-17");

-- 3.date and time formatting functions
select date_format("2025-11-17","%d,%M,%d,%y");
-- %y=year
-- %m=month number
-- %M=month name
-- %d=day of month
-- %w=weekday
select time_format("16:48:00","%h:%i:%p");
-- %H=hour(24 hours)
-- %h=hour(12 hourd)
-- %i=minutes
-- %p=am/pm

-- 4.date and time arithematic functions(add/subtract)
select date_add("2025-11-17",interval 10 day);
select date_add("2025-11-17",interval 2 month);
select date_add("2025-11-17",interval 2 year);
select adddate("2025-11-17",interval 2 month);
select timestampadd(day,5,"2025-11-17 10:54:00");
select addtime("2025-11-17 10:00:00","02:30:00");
select date_sub("2025-11-17",interval 17 day);
select subdate("2025-11-17",interval 1 month);
select subtime("2025-11-17 10:54:00","00:54:00");

-- 5.date diff functions
select datediff("2025-11-17","2025-11-10");
select timediff("16:30:00","14:00:00");