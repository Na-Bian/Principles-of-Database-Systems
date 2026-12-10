use s_t_demo;

select Sno, Sname, Sage
from student;

select *
from student
where Sdept = 'CS';

select Sno, Cno, Grade
from sc
where Grade >= 90 or Grade < 60;

select Sname, Ssex, Sage
from student
where Sage not between 19 and 20;

select Sname, Sdept
from student
where Sdept in ('MA', 'IS');

select Cno, Cname, Ccredit
from course
where Cname like '%数据%';

select Sno, Cno
from sc
where Grade is null;

select max(Grade), min(Grade), avg(Grade)
from sc
where Sno = '200215121';

select Sno, Grade
from sc
where Cno = '2'
order by Grade;

select Sdept, avg(Sage)
from student
group by Sdept;

select Sdept, avg(Sage)
from student
group by Sdept
having avg(Sage)<=19;

describe sc;

INSERT INTO course
VALUES ('9', '汇编语言程序设计', '10', 4);
