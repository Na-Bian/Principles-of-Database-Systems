use s_t_demo;

select course.cno, cname, sno, grade
from course left outer join sc on (course.cno = sc.cno);

select sno, sname, sage
from student
where sage = (select sage from student where sname = '张立');

select sno, sname, sage
from student
where sage in (select sage from student where sname = '张立');

select sno, sname, sage
from student S1
where exists(
select *
from student S2
where S1.sage = S2.sage and S2.sname = '张立');

select student.sno, sname
from student
where student.sno in(
select sc.sno
from sc
where cno = '3' and grade between 80 and 89);

select course.cno, cname
from course, sc
where course.cno = sc.cno and sc.sno = '200215122';

select course.cno, cname, sc.grade
from course, sc
where course.cno = sc.cno and sc.sno = '200215122';

select sno, cno
from sc x
where (
select avg(grade)
from sc y
where x.sno = y.sno) - grade > 5;

select sno, sname, sage
from student
where ssex = '女' and sage < all (
select sage
from student
where ssex = '男');

select sname, sdept
from student
where sno in(
select sno
from sc
where cno = '2');

set SQL_SAFE_UPDATES = 0;

update student
set sage = sage + 2
where sno in(
select sno
from sc
where grade between 80 and 89);
select * from student;

insert course (cno, cname)
values ('8', 'C语言');

insert course (cno, cname)
values ('9', '人工智能');
select * from course;

delete from course
where cname = '人工智能';
select * from course;
