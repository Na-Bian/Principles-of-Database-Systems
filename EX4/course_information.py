import os
from sql_execute import ExecuteSql, validate_input


# ====================== 课程信息查询======================
def get_cno_by_input():
    """返回用户输入的课程号"""
    while True:
        cno = input("请输入课程号：")
        if validate_input("cno", cno):
            return cno
        print("课程号输入有误，请重试！")


def select_by_cno(cno):
    """按课程号查询，返回查询结果(cno, cname, ccredit, [cpno1,...])"""
    course_sql = "SELECT * FROM course WHERE cno = %s"

    # 查询课程基本信息
    course_exec = ExecuteSql(course_sql, [cno])
    course_result = course_exec.sql_query()

    if not course_result:  # 无课程记录
        return None

    # 提取课程基本信息
    course_info = course_result[0]

    # 查询课程先修课
    cp_sql = "SELECT cpno FROM cp WHERE cno = %s"
    cp_exec = ExecuteSql(cp_sql, [cno])
    cp_result = cp_exec.sql_query() or ()
    cp_list = [cp_item[0] for cp_item in cp_result]
    return (course_info[0], course_info[1], course_info[2], cp_list)


def select_by_cname(cname):
    """按课程名查询，返回查询结果(cno, cname, ccredit, [cpno1,...])"""
    course_sql = "SELECT * FROM course WHERE cname LIKE %s"

    # 查询课程基本信息
    course_exec = ExecuteSql(course_sql, [cname])
    course_result = course_exec.sql_query()

    if not course_result:
        return None

    # 提取课程基本信息
    course_info = course_result[0]

    # 查询课程先修课
    cp_sql = "SELECT cpno FROM cp WHERE cno = %s"
    cp_exec = ExecuteSql(cp_sql, [course_info[0]])
    cp_result = cp_exec.sql_query() or ()
    cp_list = [cp_item[0] for cp_item in cp_result]
    return (course_info[0], course_info[1], course_info[2], cp_list)


def print_course_information(results):
    """格式化打印课程信息"""
    if not results:
        print("未找到任何课程记录！")
        return
    print(f"{'课程号':<12} {'课程名':<25} {'学分':<8} {'先修课':<40}")
    print("-" * 66)
    for course in results:
        cno, cname, ccredit, cp_list = course
        # 打印课程基本信息
        print(f"{cno:<12} {cname:<25} {ccredit:<8} ", end='')
        # 打印先修课
        print(' '.join(cp_list) if cp_list else "无")


def select_course_information():
    """查询课程信息"""
    os.system('cls' if os.name == 'nt' else 'clear')
    print("*" * 30)
    print("1\t查询所有信息")
    print("2\t按课程号查询")
    print("3\t按课程名查询")
    print("*" * 30)
    choice = input("请键入您的选择：")

    if choice == "1":
        exec = ExecuteSql("SELECT cno FROM course")
        cnos = exec.sql_query() or ()
        results = []
        for cno in cnos:
            # 获取每个课程的基本信息
            course = select_by_cno(cno[0])
            # 添加到结果列表
            if course:
                results.append(course)
        print_course_information(results)

    elif choice == "2":
        cno = get_cno_by_input()
        results = select_by_cno(cno)
        if results:
            print_course_information([results])
        else:
            print(f"未找到课程{cno}的记录！")

    elif choice == "3":
        cname = input("请输入课程名：")
        results = select_by_cname(cname)
        if results:
            print_course_information([results])
        else:
            print(f"未找到课程{cname}的记录！")

    else:
        print("操作已取消！")
        input("\n按任意键返回主菜单...")
        return

    input("\n按任意键返回主菜单...")
    return


# ====================== 插入/删除/修改函数======================
class InsertCourseInformation:
    """添加课程信息"""

    def __init__(self):
        self.cno = get_cno_by_input()
        self.cname = input("请输入课程名：")
        while True:
            self.ccredit = input("请输入学分：")
            if validate_input("ccredit", self.ccredit):
                self.ccredit = float(self.ccredit)
                break
            print("输入有误，请重试！")
        self.cp_inputs = [name.strip() for name in input("请输入先修课程号或课程名，用空格分隔：").split() if
                          name.strip()]
        self.is_success = True

    def insert_value(self):
        basic_sql = """INSERT INTO course(cno, cname, ccredit)
                       VALUES (%s, %s, %s)"""
        basic_para = (self.cno, self.cname, self.ccredit)
        basic_exec = ExecuteSql(basic_sql, basic_para)
        self.is_success &= basic_exec.sql_modify()

        if self.is_success:
            # 添加先修课
            for cp_input in self.cp_inputs:
                if validate_input("cno", cp_input):
                    # 输入的是课程号
                    cp_result = select_by_cno(cp_input)
                else:
                    # 输入的是课程名
                    cp_result = select_by_cname(cp_input)
                if cp_result:
                    # 获取先修课的课程号
                    cpno = cp_result[0]
                    cp_sql = """INSERT INTO cp(cno, cpno)
                                VALUES (%s, %s)"""
                    cp_para = (self.cno, cpno)
                    cp_exec = ExecuteSql(cp_sql, cp_para)
                    # 插入先修关系
                    self.is_success &= cp_exec.sql_modify()
                    if self.is_success:
                        print(f"课程{self.cname}与课程{cp_input}的先修关系已添加！")
                    else:
                        print(f"课程{self.cname}与课程{cp_input}的先修关系添加失败！")
                else:
                    # 没有当前先修课的信息
                    print(f"课程{cp_input}的信息在课程表中没有记录，本次添加已跳过，请先完善其信息！")

        if self.is_success:
            print(f"课程{self.cname}({self.cno})添加成功！")
        else:
            print(f"课程{self.cname}({self.cno})添加失败！")


def delete_by_cno():
    """按课程号删除课程信息"""
    cno = get_cno_by_input()
    results = select_by_cno(cno)
    if results:
        print_course_information([results])
        key = input("请按y确认删除该课程记录：")
        if key.lower() == "y":
            sql = "DELETE FROM course WHERE cno = %s"
            exec = ExecuteSql(sql, [cno])
            if exec.sql_modify():
                print(f"课程{cno}记录已删除！")
            else:
                print(f"课程{cno}记录删除失败！")
        else:
            print("操作已取消！")
    else:
        print(f"未找到课程{cno}的记录！")

    input("\n按任意键返回主菜单...")


def del_course_information():
    """删除课程信息"""
    os.system('cls' if os.name == 'nt' else 'clear')
    print("*" * 30)
    print("1\t按课程号删除")
    print("2\t按课程名删除")
    print("3\t删除所有未被学生选修的课程")
    print("*" * 30)
    choice = input("请键入您的选择：")

    if choice == "1":
        delete_by_cno()

    elif choice == "2":
        cname = input("请输入课程名：")
        results = select_by_cname(cname)
        if results:
            print_course_information([results])
            key = input("请按y确认删除该课程记录：")
            if key.lower() == "y":
                sql = "DELETE FROM course WHERE cname = %s"
                exec = ExecuteSql(sql, [cname])
                if exec.sql_modify():
                    print(f"课程{cname}记录已删除！")
                else:
                    print(f"课程{cname}记录删除失败！")
            else:
                print("操作已取消！")
        else:
            print(f"未找到课程{cname}的记录！")

    elif choice == "3":
        # 查询所有没有被学生选修过的课程的课程号
        sql = """
              SELECT cno, cname, ccredit
              FROM course
              WHERE NOT EXISTS(SELECT *
                               FROM sc
                               WHERE course.cno = sc.cno)"""
        exec = ExecuteSql(sql)
        results = exec.sql_query()
        if results:
            print(f"{'课程号':<12} {'课程名':<25} {'学分':<8}")
            print("-" * 66)
            for course in results:
                cno, cname, ccredit = course
                print(f"{cno:<12} {cname:<25} {ccredit:<8}")
            key = input("请按y确认删除这些课程记录：")
            if key.lower() == "y":
                del_sql = """
                          DELETE
                          FROM course
                          WHERE NOT EXISTS(SELECT *
                                           FROM sc
                                           WHERE course.cno = sc.cno)"""
                del_exec = ExecuteSql(del_sql)
                if del_exec.sql_modify():
                    print(f"课程记录已删除！")
                else:
                    print(f"课程记录删除失败！")
            else:
                print("操作已取消！")
        else:
            print(f"未找到符合条件的课程记录！")

    else:
        print("操作已取消！")
        input("\n按任意键返回主菜单...")
        return

    input("\n按任意键返回主菜单...")
    return


class UpdateCourseInformation:
    """修改课程信息"""

    def __init__(self):
        self.cno = None
        self.results = None
        self.is_success = True

    def select_course(self):
        """查询要修改的课程信息"""
        os.system('cls' if os.name == 'nt' else 'clear')

        while True:
            course_input = input("请输入课程号或课程名：").strip()
            if not course_input:
                print("输入有误，请重试！")
                continue
            if validate_input("cno", course_input):
                # 输入的是课程号
                self.results = select_by_cno(course_input)
                if self.results:
                    self.cno = course_input  # 提取课程号
                    return True
            else:
                # 输入的不是课程号
                self.results = select_by_cname(course_input)
                if self.results:
                    # 查询到信息，为有效记录
                    self.cno = self.results[0]  # 提取课程号
                    return True

            choice = input(f"没有找到课程{course_input}的记录，按c取消输入：")
            if choice.lower() == "c":
                return False

    def update_course(self):
        """修改课程信息"""
        if not self.results:
            return

        os.system('cls' if os.name == 'nt' else 'clear')
        print_course_information([self.results])
        print("*" * 30)
        print("1\t修改课程号")
        print("2\t修改课程名")
        print("3\t修改课程学分")
        print("4\t删除先修课")
        print("5\t添加先修课")
        print("*" * 30)
        choice = input("请键入您的选择：")

        if choice == "1":
            new_cno = get_cno_by_input()
            basic_sql = "UPDATE course SET cno = %s WHERE cno = %s"
            basic_para = (new_cno, self.cno)
            basic_exec = ExecuteSql(basic_sql, basic_para)
            self.is_success &= basic_exec.sql_modify()
            if self.is_success:
                self.cno = new_cno  # 更新当前sno
                # 更新cp表
                cp_sql = "UPDATE cp SET cno = %s WHERE cno = %s"
                cp_exec = ExecuteSql(cp_sql, self.exec.para)
                self.is_success &= cp_exec.sql_modify()

        elif choice == "2":
            new_cname = input("请输入新的课程名：")
            sql = "UPDATE course SET cname = %s WHERE cno = %s"
            para = (new_cname, self.cno)
            exec = ExecuteSql(sql, para)
            self.is_success &= exec.sql_modify()

        elif choice == "3":
            while True:
                new_ccredit = input("请输入新的学分：")
                if validate_input("ccredit", new_ccredit):
                    break
                print("输入有误，请重试！")
            sql = "UPDATE course SET ccredit = %s WHERE cno = %s"
            para = (new_ccredit, self.cno)
            exec = ExecuteSql(sql, para)
            self.is_success &= exec.sql_modify()

        elif choice == "4":
            cp_inputs = [name.strip() for name in input("请输入先修课程号或课程名，用空格分隔：").split() if name.strip()]
            for cp_input in cp_inputs:
                # 获取先修课的课程号
                if not validate_input("cno", cp_input):
                    # 输入的不是课程号
                    cp_input = select_by_cname(cp_input)[0]  # 通过课程名查找获取课程号
                if cp_input in self.results[3]:
                    sql = "DELETE FROM cp WHERE cno = %s AND cpno = %s"
                    para = (self.cno, cp_input)
                    exec = ExecuteSql(sql, para)
                    self.is_success &= exec.sql_modify()
                else:
                    print(f"课程{cp_input}输入有误，已跳过！")

        elif choice == "5":
            cp_inputs = [name.strip() for name in input("请输入先修课程号或课程名，用空格分隔：").split() if name.strip()]
            for cp_input in cp_inputs:
                # 获取先修课的课程号
                if not validate_input("cno", cp_input):
                    # 输入的不是课程号
                    cp_input = select_by_cname(cp_input)[0]  # 通过课程名查找获取课程号
                if cp_input:
                    sql = """INSERT INTO cp(cno, cpno)
                             VALUES (%s, %s)"""
                    para = (self.cno, cp_input)
                    exec = ExecuteSql(sql, para)
                    # 插入先修关系
                    self.is_success &= exec.sql_modify()
                else:
                    # 没有当前先修课的信息
                    print(f"课程{cp_input}的信息在课程表中没有记录，本次添加已跳过，请先完善其信息！")

        else:
            print("操作已取消！")
            input("\n按任意键返回主菜单...")
            return

        if self.is_success:
            print(f"课程{self.cno}的信息修改成功！")
        else:
            print(f"课程{self.cno}的信息修改失败！")

        input("\n按任意键返回主菜单...")


# ====================== 主菜单 ======================
def menu():
    while True:
        os.system('cls' if os.name == 'nt' else 'clear')
        print("课程信息管理")
        print("*" * 30)
        print("1\t添加课程信息")
        print("2\t删除课程信息")
        print("3\t修改课程信息")
        print("4\t查询课程信息")
        print("其他\t返回主菜单")
        print("*" * 30)
        choice = input("请键入您的选择：")

        if choice == "1":
            os.system('cls' if os.name == 'nt' else 'clear')
            while True:
                ist = InsertCourseInformation()
                ist.insert_value()
                key = input("请按c以继续添加课程信息，或按其他键返回菜单：")
                if not key.lower() == "c":
                    break
        elif choice == "2":
            del_course_information()
        elif choice == "3":
            upt = UpdateCourseInformation()
            if upt.select_course():  # 只有查询到课程才执行修改
                upt.update_course()
        elif choice == "4":
            select_course_information()
        else:
            input("\n退出课程信息管理模块...")
            break
