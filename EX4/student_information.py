import os
from sql_execute import ExecuteSql, validate_input


# ====================== 学生信息查询======================
def get_sno_by_input():
    """返回用户输入的学号"""
    while True:
        sno = input("请输入学号：")
        if validate_input("sno", sno):
            return sno
        print("学号必须为10位，请重试！")


def select_by_sno(sno):
    """按学号查询，返回查询结果"""
    sql = "SELECT * FROM student WHERE sno = %s"
    exec = ExecuteSql(sql, [sno])
    return exec.sql_query()


def select_by_sname(sname):
    """按姓名查询，返回查询结果"""
    sql = "SELECT * FROM student WHERE sname LIKE %s"
    exec = ExecuteSql(sql, [sname])
    return exec.sql_query()


def print_student_information(results):
    """格式化打印学生信息"""
    if not results:
        return
    print(f"{'学号':<15} {'姓名':<14} {'性别':<8} {'年龄':<6} {'系':<24}")
    print("-" * 66)
    for student in results:
        sno, sname, ssex, sage, sdept = student
        print(f"{sno:<15} {sname:<14} {ssex:<8} {sage:<6} {sdept:<24}")


def select_student_information():
    """查询学生信息"""
    os.system('cls' if os.name == 'nt' else 'clear')
    print("*" * 30)
    print("1\t查询所有信息")
    print("2\t按学号查询")
    print("3\t按姓名查询")
    print("4\t按系查询")
    print("*" * 30)
    choice = input("请键入您的选择：")

    if choice == "1":
        exec = ExecuteSql("SELECT * FROM student")
        results = exec.sql_query()
        if results:
            print_student_information(results)
        else:
            print("未找到任何学生记录！")

    elif choice == "2":
        sno = get_sno_by_input()
        results = select_by_sno(sno)
        if results:
            print_student_information(results)
        else:
            print(f"未找到学生{sno}的记录！")

    elif choice == "3":
        sname = input("请输入姓名：")
        results = select_by_sname(sname)
        if results:
            print_student_information(results)
        else:
            print(f"未找到学生{sname}的记录！")

    elif choice == "4":
        sdept = input("请输入系名：")
        exec = ExecuteSql("SELECT * FROM student WHERE sdept = %s", [sdept])
        results = exec.sql_query()
        if results:
            print_student_information(results)
        else:
            print(f"未找到{sdept}的学生记录！")

    else:
        print("操作已取消！")
        input("\n按任意键返回主菜单...")
        return

    input("\n按任意键返回主菜单...")
    return


# ====================== 插入/删除/修改函数======================
def insert_student_information():
    """添加学生信息"""
    os.system('cls' if os.name == 'nt' else 'clear')
    while True:
        # 输入验证
        sno = get_sno_by_input()
        sname = input("请输入姓名：")

        while True:
            ssex = input("请输入性别（男/女）：")
            if validate_input("ssex", ssex):
                break
            print("性别只能为男/女，请重试！")

        while True:
            sage = input("请输入年龄：")
            if validate_input("sage", sage):
                break
            print("年龄必须为15-100之间的数字，请重试！")

        sdept = input("请输入系别：")

        sql = """INSERT INTO student(sno, sname, ssex, sage, sdept)
                 VALUES (%s, %s, %s, %s, %s)"""
        exec = ExecuteSql(sql, (sno, sname, ssex, sage, sdept))
        if exec.sql_modify():
            print(f"学生{sname}({sno})添加成功！")
        else:
            print(f"学生{sname}({sno})添加失败！")

        key = input("请按c以继续输入学生信息，或按其他键返回主菜单：")
        if not key.lower() == "c":
            break


def delete_by_sno():
    """按学号删除学生信息"""
    sno = get_sno_by_input()
    results = select_by_sno(sno)
    if results:
        print_student_information(results)
        key = input("请按y确认删除该学生记录：")
        if key.lower() == "y":
            sql = "DELETE FROM student WHERE sno = %s"
            exec = ExecuteSql(sql, [sno])
            if exec.sql_modify():
                print(f"学生{sno}记录已删除！")
            else:
                print(f"学生{sno}记录删除失败！")
        else:
            print("操作已取消！")
    else:
        print(f"未找到学生{sno}的记录！")

    input("\n按任意键返回主菜单...")


def del_student_information():
    """删除学生信息"""
    os.system('cls' if os.name == 'nt' else 'clear')
    print("*" * 30)
    print("1\t按学号删除")
    print("2\t按姓名删除")
    print("*" * 30)
    choice = input("请键入您的选择：")

    if choice == "1":
        delete_by_sno()

    elif choice == "2":
        sname = input("请输入姓名：")
        results = select_by_sname(sname)
        if len(results) == 1:
            print_student_information(results)
            key = input("请按y确认删除该学生记录：")
            if key.lower() == "y":
                sql = "DELETE FROM student WHERE sname = %s"
                exec = ExecuteSql(sql, [sname])
                if exec.sql_modify():
                    print(f"学生{sname}记录已删除！")
                else:
                    print(f"学生{sname}记录删除失败！")
            else:
                print("操作已取消！")
        elif len(results) > 1:
            print_student_information(results)
            key = input("查询到多条记录，请按m确认删除所有同名记录，或按s通过学号删除：")
            if key.lower() == "m":
                sql = "DELETE FROM student WHERE sname = %s"
                exec = ExecuteSql(sql, [sname])
                if exec.sql_modify():
                    print(f"所有姓名为{sname}的学生记录已删除！")
                else:
                    print(f"删除失败！")
            elif key.lower() == "s":
                delete_by_sno()
            else:
                print("操作已取消！")
        else:
            print(f"未找到学生{sname}的记录！")

    else:
        print("操作已取消！")
        input("\n按任意键返回主菜单...")
        return

    input("\n按任意键返回主菜单...")
    return


class UpdateStudentInformation:
    """修改学生信息"""

    def __init__(self):
        self.sno = None
        self.results = None
        self.exec = ExecuteSql()
        self.is_success = True

    def select_student(self):
        """查询要修改的学生信息"""
        os.system('cls' if os.name == 'nt' else 'clear')
        print("*" * 30)
        print("1\t按学号查询要修改的学生")
        print("2\t按姓名查询要修改的学生")
        print("*" * 30)
        choice = input("请键入您的选择：")

        if choice == "1":
            self.sno = get_sno_by_input()
            self.results = select_by_sno(self.sno)
            if not self.results:
                print(f"未找到学生{self.sno}的记录！")
                input("\n按任意键返回主菜单...")
                return False

        elif choice == "2":
            sname = input("请输入姓名：")
            self.results = select_by_sname(sname)
            if len(self.results) == 1:
                self.sno = self.results[0][0]
            elif len(self.results) > 1:
                print_student_information(self.results)
                key = input("查询到多条记录，请按y通过输入学号确认要修改的学生：")
                if key.lower() == "y":
                    self.sno = get_sno_by_input()
                    self.results = select_by_sno(self.sno)
                else:
                    print("操作已取消！")
                    input("\n按任意键返回主菜单...")
                    return False
            else:
                print(f"未找到学生{sname}的记录！")
                input("\n按任意键返回主菜单...")
                return False

        else:
            print("操作已取消！")
            input("\n按任意键返回主菜单...")
            return

        return True

    def update_student(self):
        """修改学生信息"""
        if not self.results:
            return

        os.system('cls' if os.name == 'nt' else 'clear')
        print_student_information(self.results)
        print("*" * 30)
        print("1\t修改学生学号")
        print("2\t修改学生姓名")
        print("3\t修改学生年龄")
        print("4\t修改学生系别")
        print("*" * 30)
        choice = input("请键入您的选择：")

        if choice == "1":
            new_sno = get_sno_by_input()
            self.exec.sql = "UPDATE student SET sno = %s WHERE sno = %s"
            self.exec.para = (new_sno, self.sno)
            self.is_success &= self.exec.sql_modify()
            if self.is_success:
                self.sno = new_sno  # 更新当前sno

        elif choice == "2":
            new_sname = input("请输入新的姓名：")
            self.exec.sql = "UPDATE student SET sname = %s WHERE sno = %s"
            self.exec.para = (new_sname, self.sno)
            self.is_success &= self.exec.sql_modify()

        elif choice == "3":
            while True:
                new_age = input("请输入新的年龄：")
                if validate_input("sage", new_age):
                    break
                print("年龄必须是15-100之间的数字，请重试！")
            self.exec.sql = "UPDATE student SET sage = %s WHERE sno = %s"
            self.exec.para = (new_age, self.sno)
            self.is_success &= self.exec.sql_modify()

        elif choice == "4":
            new_dept = input("请输入新的系别：")
            self.exec.sql = "UPDATE student SET sdept = %s WHERE sno = %s"
            self.exec.para = (new_dept, self.sno)
            self.is_success &= self.exec.sql_modify()

        else:
            print("操作已取消！")
            input("\n按任意键返回主菜单...")
            return

        if self.is_success:
            print(f"学生{self.sno}的信息修改成功！")
        else:
            print(f"学生{self.sno}的信息修改失败！")

        input("\n按任意键返回主菜单...")


# ====================== 主菜单 ======================
def menu():
    while True:
        os.system('cls' if os.name == 'nt' else 'clear')
        print("学生信息管理")
        print("*" * 30)
        print("1\t添加学生信息")
        print("2\t删除学生信息")
        print("3\t修改学生信息")
        print("4\t查询学生信息")
        print("其他\t返回主菜单")
        print("*" * 30)
        choice = input("请键入您的选择：")

        if choice == "1":
            insert_student_information()
        elif choice == "2":
            del_student_information()
        elif choice == "3":
            upt = UpdateStudentInformation()
            if upt.select_student():  # 只有查询到学生才执行修改
                upt.update_student()
        elif choice == "4":
            select_student_information()
        else:
            input("\n退出学生信息管理模块...")
            break
