import os
from sql_execute import ExecuteSql, validate_input
from student_information import get_sno_by_input, select_by_sno, select_by_sname, print_student_information
from course_information import select_by_cno, select_by_cname


# ====================== 成绩统计分析======================

def analyse_grades():
    os.system('cls' if os.name == 'nt' else 'clear')
    print("*" * 30)
    print("1\t按系统计成绩")
    print("2\t按系成绩排名")
    print("3\t查询学生成绩")
    print("*" * 30)
    choice = input("请键入您的选择：")

    if choice == "1":
        # 查询平均成绩、最好成绩、最差成绩
        sql = """SELECT sdept, avg(grade), max(grade), min(grade), count(grade)
                 FROM student
                          natural join sc
                 GROUP BY sdept
                 ORDER BY sdept"""
        exec = ExecuteSql(sql)
        results = exec.sql_query()

        if not results:
            print("暂无统计数据！")
            input("\n按任意键返回主菜单...")
            return

        # 转换为列表
        results = [list(row) for row in results]

        # 查询优秀率
        excel_sql = """SELECT sdept, count(grade)
                       FROM student
                                natural join sc
                       WHERE grade >= 80
                       GROUP BY sdept
                       ORDER BY sdept"""
        excel_exec = ExecuteSql(excel_sql)
        excels = excel_exec.sql_query() or ()
        # 转换为字典
        excel_dict = {sdept: excel_count for sdept, excel_count in excels}
        # 添加到results
        for result in results:
            # 获取当前院系
            sdept = result[0]
            # 总人数
            total = result[4]
            excel_count = excel_dict.get(sdept, 0)
            result.append((excel_count / total) if total > 0 else 0.0)

        # 查询不及格人数
        not_pass_sql = """
                       SELECT sdept, count(grade)
                       FROM student
                                natural join sc
                       WHERE grade < 60
                       GROUP BY sdept
                       ORDER BY sdept """
        not_pass_exec = ExecuteSql(not_pass_sql)
        not_passes = not_pass_exec.sql_query() or ()
        not_pass_dict = {sdept: count for sdept, count in not_passes}
        # 添加到results
        for result in results:
            # 获取当前院系
            sdept = result[0]
            np_count = not_pass_dict.get(sdept, 0)
            result.append(np_count)

        # 打印查询结果
        print(f"{'系':<24} {'平均成绩':<10} {'最好成绩':<8} {'最差成绩':<8} {'优秀率':<10} {'不及格人数':<8}")
        print("-" * 88)
        for result in results:
            print(
                f"{result[0]:<24} {result[1]:<10.2f} {result[2]:<8} {result[3]:<8} {result[5] * 100:10.2f}%\t{result[6]:<8}")

    elif choice == "2":
        # 找出所有系
        sql = """SELECT DISTINCT sdept
                 FROM student
                          natural join sc"""
        exec = ExecuteSql(sql)
        results = exec.sql_query()
        sdept_list = [row[0] for row in results]
        for sdept in sdept_list:
            grade_sql = """SELECT sname, cname, grade
                           FROM student,
                                course,
                                sc
                           WHERE student.sno = sc.sno
                             AND course.cno = sc.cno
                             AND sdept = %s
                           ORDER BY grade DESC"""
            grade_exec = ExecuteSql(grade_sql, [sdept])
            results = grade_exec.sql_query()
            print(f"{"*" * 30}{sdept}{"*" * 30}")
            print(f"{'姓名':<14} {'课程':<25} {'成绩':<8}")
            print("-" * 66)
            for result in results:
                print(f"{result[0]:<14} {result[1]:<25} {result[2]}")

    elif choice == "3":
        sno = get_sno_by_input()
        results = select_by_sno(sno)
        if results:
            print_student_information(results)
        else:
            print(f"未找到学生{sno}的记录！")
        sql = """SELECT cname, grade
                 FROM course
                          natural join sc
                 WHERE sno = %s"""
        exec = ExecuteSql(sql, [sno])
        sc_results = exec.sql_query()
        if not sc_results:
            print(f"未找到学生{sno}的选课记录！")
        print(f"{'课程':<25} {'成绩':<8}")
        print("-" * 66)
        for sc in sc_results:
            print(f"{sc[0]:<25} {sc[1]:<8}")

    else:
        print("操作已取消！")
        input("\n按任意键返回主菜单...")
        return

    input("\n按任意键返回主菜单...")
    return


class InsertSc():
    """添加选课信息"""
    def __init__(self):

        while True:
            student_input = input("请输入学生学号或姓名：").strip()
            if not student_input:
                print("输入有误，请重试！")
                continue
            if validate_input("sno", student_input):
                # 输入的是学号
                student_result = select_by_sno(student_input)
                if student_result:
                    # 查询到信息，为有效记录
                    self.sno = student_input  # 提取学号
                    break
            else:
                # 输入的不是学号
                student_result = select_by_sname(student_input)
                if student_result:
                    # 查询到信息，为有效记录
                    self.sno = student_result[0][0]  # 提取学号
                    break

            print(f"没有找到学生{student_input}的记录，请重试！")

        while True:
            course_input = input("请输入课程号或课程名：").strip()
            if not course_input:
                print("输入有误，请重试！")
                continue
            if validate_input("cno", course_input):
                # 输入的是课程号
                course_result = select_by_cno(course_input)
                if course_result:
                    self.cno = course_input  # 提取课程号
                    break
            else:
                # 输入的不是课程号
                course_result = select_by_cname(course_input)
                if course_result:
                    # 查询到信息，为有效记录
                    self.cno = course_result[0]  # 提取课程号
                    break

            print(f"没有找到课程{course_input}的记录！")

    def insert_value(self):
        # 输入成绩
        while True:
            grade = input("请输入成绩，或按回车取消：").strip()
            if not grade.isdigit():
                self.grade = None
                break
            if validate_input("grade", grade):
                self.grade = int(grade)
                break
            print("输入有误，请重试！")

        sql = "INSERT INTO sc (sno, cno, grade) VALUES (%s, %s, %s)"
        exec = ExecuteSql(sql, (self.sno, self.cno, self.grade))
        if exec.sql_modify():
            print(f"学生{self.sno}，课程{self.cno}，成绩{self.grade}记录添加成功")
        else:
            print(f"学生{self.sno}，课程{self.cno}，成绩{self.grade}记录添加失败")


def select_sc(sno, cno):
    sql = "SELECT * FROM sc WHERE sno = %s AND cno = %s"
    exec = ExecuteSql(sql, (sno, cno))
    return exec.sql_query()


def del_sc_information():
    """删除选课信息"""
    os.system('cls' if os.name == 'nt' else 'clear')
    info = InsertSc()

    # 检查选课记录是否存在
    results = select_sc(info.sno, info.cno)
    if not results:
        print(f"学生{info.sno} 课程{info.cno} 无选课记录！")
        input("\n按任意键返回主菜单...")
        return

    key = input(f"请按y确认删除学生{info.sno}，课程{info.cno}，成绩{results[0][2]}的选课记录：").strip()
    if key.lower() == "y":
        sql = "DELETE FROM sc WHERE sno = %s AND cno = %s"
        exec = ExecuteSql(sql, (info.sno, info.cno))
        if exec.sql_modify():
            print(f"学生{info.sno}，课程{info.cno}的选课记录删除成功！")
        else:
            print(f"学生{info.sno}，课程{info.cno}的选课记录删除失败！")
    else:
        print("操作已取消！")

    input("\n按任意键返回主菜单...")


def update_sc_grade():
    """修改选课成绩"""
    os.system('cls' if os.name == 'nt' else 'clear')
    info = InsertSc()

    # 检查选课记录是否存在
    results = select_sc(info.sno, info.cno)
    if not results:
        print(f"学生{info.sno} 课程{info.cno} 无选课记录！")
        input("\n按任意键返回主菜单...")
        return

    key = input(f"请按y确认修改学生{info.sno}，课程{info.cno}，成绩{results[0][2]}的选课成绩：").strip()
    if key.lower() == "y":
        # 输入成绩
        while True:
            new_grade = input("请输入新的成绩，或按回车取消：").strip()

            if not new_grade:
                print("操作已取消！")
                input("\n按任意键返回主菜单...")
                return

            if new_grade.isdigit() and validate_input("grade", new_grade):
                new_grade = int(new_grade)
                break
            print("输入有误，请重试！")

        sql = "UPDATE sc SET grade = %s WHERE sno = %s AND cno = %s"
        exec = ExecuteSql(sql, (new_grade, info.sno, info.cno))
        if exec.sql_modify():
            print(f"学生{info.sno}，课程{info.cno}，成绩从{results[0][2]}修改为{new_grade}！")
        else:
            print(f"学生{info.sno}，课程{info.cno}，成绩{info.grade}的选课成绩修改失败！")
    else:
        print("操作已取消！")

    input("\n按任意键返回主菜单...")


# ====================== 主菜单 ======================
def menu():
    while True:
        os.system('cls' if os.name == 'nt' else 'clear')
        print("选课与成绩管理")
        print("*" * 30)
        print("1\t添加选课信息")
        print("2\t删除选课信息")
        print("3\t修改选课成绩")
        print("4\t成绩统计分析")
        print("其他\t返回主菜单")
        print("*" * 30)
        choice = input("请键入您的选择：")

        if choice == "1":
            os.system('cls' if os.name == 'nt' else 'clear')
            while True:
                ist = InsertSc()
                ist.insert_value()
                key = input("请按c以继续添加选课信息，或按其他键返回主菜单：")
                if not key.lower() == "c":
                    break
        elif choice == "2":
            del_sc_information()
        elif choice == "3":
            update_sc_grade()
        elif choice == "4":
            analyse_grades()
        else:
            input("\n退出选课成绩管理模块...")
            break
