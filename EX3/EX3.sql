use s_t_demo;

create view CS_view
as
select * from student
where Sdept = 'CS';

select * from CS_view;

select *
from CS_view
where sno in(
select sno
from sc
where cno = '1');

create view IS_view
as
select student.*, Grade, Cno
from student, sc
where student.sno = sc.sno and sdept = 'IS' and grade > 80;

select * from IS_view;

SELECT *
FROM IS_View
WHERE Sdept = 'IS' AND Grade > 80;

drop view IS_view;

grant select, update
on s_t_demo.student
to 'U1'@'localhost';

grant insert
on s_t_demo.sc
to 'U2'@'localhost';

revoke all privileges
on s_t_demo.student
from 'U1'@'localhost';


DELIMITER $$

create trigger upt_trg
after update on sc
for each row
BEGIN
	IF new.grade >= 95 AND
    (select Scholarship
    from student
    where sno = new.sno) = '否' THEN 
    update student 
    set scholarship = '是' 
    where sno = new.sno;
    
    ELSEIF new.grade < 95 AND
    old.grade >= 95 AND 
    (select max(grade)
    from sc
    where sno = new.sno and cno <> new.cno) < 95 THEN
    update student
    set scholarship = '否'
    where sno = new.sno;
    
    END IF;
END$$

DELIMITER ;

update sc
set grade = '98'
where sno = '200215121' and cno = '1';

select *
from student
where sno = '200215121';

update sc
set grade = '80'
where sno = '200215121' and cno = '1';

select *
from student
where sno = '200215121';

drop trigger upt_trg;

delimiter //
create procedure cal_grade(
)
begin
	select avg(grade), max(grade)
    from sc
    natural join student
    where sdept = 'CS';
end //
delimiter ;

call cal_grade();

select @avg, @max;

DELIMITER //
CREATE FUNCTION sno_all_grade(
	student_no CHAR(9)
)
RETURNS BOOLEAN
NOT DETERMINISTIC
MODIFIES SQL DATA
BEGIN
    DECLARE row_count INT;
    
    DROP TEMPORARY TABLE IF EXISTS temp_grade;
    CREATE TEMPORARY TABLE temp_grade (
        sname CHAR(20),
        cname CHAR(40),
        grade SMALLINT
    );

    INSERT INTO temp_grade
    SELECT s.sname, c.cname, sc.grade
    FROM sc
    NATURAL JOIN student s
    NATURAL JOIN course c
    WHERE sc.sno = student_no;
    
    SELECT COUNT(*) INTO row_count FROM temp_grade;
    
    RETURN IF(row_count > 0, 1, 0);
END //
DELIMITER ;

select sno_all_grade('200215122') as result;

select * from temp_grade;
	
alter table sc
add constraint c1 check (grade >= 0 and grade <= 100);

update sc
set grade = 120
where sno = '200215121' and cno = '1';

SELECT *
FROM SC
WHERE Sno = '200215121' AND cno = '1';


select * from sc;
