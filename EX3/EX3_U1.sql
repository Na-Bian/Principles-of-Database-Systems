use s_t_demo;

select * from student;

set sql_safe_updates = 0;

update student
set sage = sage + 1;

select * from student;

delete from student
where sdept = 'IS';

select *
from sc
where sno in(
select sno
from student
where sdept = 'CS');

select * from student;
