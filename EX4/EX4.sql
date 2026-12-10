create schema student_manage_system;

use student_manage_system;

create table student(
	Sno		char(10) primary key,
	Sname	varchar(30),
	Ssex	char(2),
	Sage	numeric(2,0),
	Sdept 	varchar(30)
);

create table course(
	Cno		char(7) primary key,
	Cname	varchar(30),
	Ccredit	float
);

create table sc(
	Sno		char(10),
    Cno		char(7),
    Grade	smallint,
    primary key (Sno, Cno),
    foreign key (Sno) references student(Sno),
    foreign key (Cno) references course(Cno)
);

create table cp(
    Cno		char(7),
    Cpno	char(7),
    primary key (Cno, Cpno),
    foreign key (Cno) references course(Cno),
    foreign key (Cpno) references course(Cno)
);

describe student;
