import pymysql
import re

# 数据库连接配置
CONFIG = {
    'host': 'localhost',
    'user': 'root',
    'password': '123456',
    'database': 'student_manage_system',
    'charset': 'utf8'
}


def get_db_connection():
    """获取数据库连接"""
    try:
        conn = pymysql.connect(**CONFIG)
        return conn
    except pymysql.MySQLError as error:
        print(f"连接出错：{error}")
        return None


def validate_input(input_type, value):
    """数据输入验证"""
    if input_type == "sno":
        sno_pattern = r'^U20\d{7}$'  # 学号为 U20 + 7位数字
        return re.match(sno_pattern, value)
    elif input_type == "sage":
        return value.isdigit() and 15 <= int(value) <= 100  # 假设年龄为 15-100
    elif input_type == "ssex":
        return value in ["男", "女"]  # 性别只能为男/女
    elif input_type == "cno":
        cno_pattern = r'^[A-Z]{3}\d{4}$'  # 课程号为 7 位，且开头三位为大写字母
        return re.match(cno_pattern, value)
    elif input_type == "ccredit":
        try:
            credit = float(value)
        except ValueError:
            return False
        # 假设学分不超过 10 学分
        return 0 < credit <= 10
    elif input_type == "grade":
        return value.isdigit() and 0 <= int(value) <= 100  # 成绩为 0~100 分


class ExecuteSql:
    """SQL语句执行类"""

    def __init__(self, sql=None, para=None):
        self.conn = get_db_connection()
        self.sql = sql
        self.para = para

    def sql_query(self):
        """SELECT语句执行函数"""
        if not self.conn:
            print("服务器连接失败！")
            input("按回车键继续...")
            return None
        try:
            with self.conn.cursor() as cursor:
                cursor.execute(self.sql, self.para or ())
                return cursor.fetchall()
        except pymysql.MySQLError as error:
            print(f"遇到错误:{error}")
            input("按回车键继续...")
            return None
        finally:
            self.conn.close()

    def sql_modify(self):
        """INSERT/UPDATE/DELETE语句执行函数"""
        if not self.conn:
            print("服务器连接失败！")
            input("按回车键继续...")
            return False
        try:
            with self.conn.cursor() as cursor:
                cursor.execute(self.sql, self.para or ())
            # 提交事务
            self.conn.commit()
            return True
        except pymysql.MySQLError as error:
            self.conn.rollback()  # 失败回滚
            print(f"操作错误:{error}")
            input("按回车键继续...")
            return False
        finally:
            self.conn.close()
