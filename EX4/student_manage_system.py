import os
import student_information
import course_information
import sc

if __name__ == '__main__':
    while True:
        os.system('cls' if os.name == 'nt' else 'clear')
        print("学生管理系统")
        print("*" * 30)
        print("1\t\t学生信息管理")
        print("2\t\t课程信息管理")
        print("3\t\t选课与成绩管理")
        print("其他\t\t退出管理系统")
        print("*" * 30)
        choice = input("请键入您的选择：")
        if choice == "1":
            student_information.menu()
        elif choice == "2":
            course_information.menu()
        elif choice == "3":
            sc.menu()
        else:
            input("\n退出学生管理系统...")
            break
