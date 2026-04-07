-- 1.	Display all columns from the students table.
SELECT * FROM python_sql.students;

-- 2.	Retrieve only the Name, Age, and Location of all students.
select name, age, location
from python_sql.students;

-- 3.	Show details of students who are older than 25.
select * from python_sql.students
where age > 25;

-- 4.	List the names of students from Delhi.
select name from python_sql.students
where location='delhi';

-- 5.	Retrieve all students whose Gender is Female.
select * from python_sql.students
where gender='female';

-- 6.	Show all students enrolled after '2023-05-01'.
select * from python_sql.students
where Enrolment_Date>'2023-05-01';

-- 7.	Display all students with more than 5 years of experience (exp_years > 5).
select * from python_sql.students
where exp_years>5;

-- 8.	Display all student names and experience, ordered by exp_years in descending order.
select * from python_sql.students
order by exp_years desc;

-- 9.	Retrieve all students sorted by their Location alphabetically.
select * from python_sql.students
order by Location;

-- 10.	Display the Name and Age of students, but rename columns as Student_Name and Student_Age.
select name as Student_Name, age as Student_Age
from python_sql.students;

-- 11.	Show the top 5 oldest students.
select * from python_sql.students
order by age desc
limit 5;

-- 12.	Find the total number of students.
select count(*)
from python_sql.students;

-- 13.	Count how many students are from each Location.
select location , count(*)
from python_sql.students
group by Location;

-- 14.	Find the average age of students by gender.
select gender,avg(age) as Average_Age
from python_sql.students
group by gender;

-- 15.	Find the maximum and minimum years of experience among all students.
select max(exp_years) as max_exp, min(exp_years) as min_exp
from python_sql.students;

-- 16.	Find how many students have more than 7 years of experience per location.
select location, count(*)
from python_sql.students
where exp_years>7
group by Location;

-- 17.	Get the average experience (exp_years) of students enrolled after '2023-01-01'.
select avg(exp_years)
from python_sql.students
where Enrolment_Date>'2023-01-01';

-- 18.	Show students aged between 25 and 30.
select * from python_sql.students
where age between 25 and 30;

-- 19.	Display students where location start with the letter 'B'.
select * from python_sql.students
where Location like 'B%';

-- 20.	Retrieve students from either 'Chennai' or 'Mumbai'.
select * from python_sql.students
where location in('chennai', 'mumbai');

-- 21.	Show students whose experience (exp_years) is NOT between 5 and 8.
select * from python_sql.students
where exp_years not between 5 and 8;

-- 22.	Display all students whose location name ends with 'i'.
select * from python_sql.students
where Location like '%i';

-- 23.	Find students whose experience is above the average experience of all students.
select * from python_sql.students
where exp_years > (select avg(exp_years) from python_sql.students);

-- 24.	Show the youngest student’s details using a subquery.
select * from python_sql.students
where age = (select min(age) from python_sql.students);
 
-- 25.	List all students who have the same experience as the student with Student_ID = 'S003'.
select * from python_sql.students
where exp_years =(select exp_years from python_sql.students where Student_ID = 'S003');

-- 26.	Find locations that have more than 2 students enrolled.
select location, count(*)
from python_sql.students
group by Location
having count(*)>2;

-- 27.	Update the experience of all students in Delhi by adding 1 year.
update python_sql.students
set exp_years = exp_years+1
where location='delhi';

-- 28.	Change the location of student S001 to 'Hyderabad'.
update python_sql.students
set location = 'Hyderabad'
where student_id = 'S001';

-- 29.	Delete all students who have less than 3 years of experience.
delete from python_sql.students
where exp_years<3;

-- 30.	Delete students who enrolled before '2023-01-01'.
delete from python_sql.students
where Enrolment_Date<'2023-01-01';
