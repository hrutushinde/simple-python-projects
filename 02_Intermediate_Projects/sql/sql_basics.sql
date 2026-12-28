CREATE table emp (
	id INT primary key , 
    name text ,
    dept text ,
    salary real);
    
INSERT INTO emp VALUES
(1 , 'A' , 'AI' , 90000),
(2 , 'B' , 'AI' , 70000),
(3 , 'C' , 'HR' , 50000),
(4 , 'D' , 'HR' , 55000),
(5 , 'E' , 'IT' , 65000);

SELECT name , salary from emp;

select * from emp;

select * from emp
where salary > 60000; 

select * from emp 
where dept = 'AI';

select * from emp
where salary between 50000 AND 70000;

SELECT * FROM emp 
where dept IN ('AI','HR');

SELECT * FROM emp
where name LIKE 'A%';

select distinct dept 
from emp;

select * from emp
order by salary DESC;

select * from emp
order by salary DESC
LIMIT 2;

SELECT COUNT(*) FROM emp;

select sum(salary) from emp;

select avg(salary) from emp;

select max(salary) from emp;

select min(salary) from emp;

select dept,
count(*) from emp group by dept; 

select dept,
avg(salary) from emp group by dept;

select dept ,
count(*) from emp 
group by dept having count(*) >=2; 

select dept ,
AVG(salary) from emp
group by dept having avg(salary) > 60000;

select max(salary) from emp 
where salary < (select max(salary) from emp); 