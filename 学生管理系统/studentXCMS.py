# 导包
from student import student
class studentcms:
    # 该魔法方法用于构建初始化信息
    def __init__(self):
    # 创建一个空列表
        self.stu_list=[
            student('cao cao','nan',12,21213,'ai chi yu'),
            student('liu bei', 'nan', 22, 2113, 'ai chi mo'),
            student('sun quan', 'nan', 32, 2123, 'ai chi niu')
        ]
    def show(self):
        print('-'*23)
        print("学生管理信息2.0版本")
        print("\t1.添加学员")
        print("\t2.修改学员")
        print("\t3.删除学员")
        print("\t4.查询某个学员")
        print("\t5.显示所有学员")
        print("\t6.保存信息")
        print("\t0.退出系统")
        print('-' * 23)
    # 定义函数，实现打印
    def print(self):
        pass
    # 定义函数，实现添加
    def add(self):
        name=input("请输入添加的姓名：")
        gender = input("请输入添加的性别：")
        age = input("请输入添加的年龄：")
        phone = input("请输入添加的电话：")
        desc = input("请输入添加的描述信息：")
        # 封装这些信息到一个学生对象里面，方便下面的调入
        stu=student(name,gender,age,phone,desc)
        # 方便调入
        self.stu_list.append(stu)
        # 提示
        print("添加学生信息成功")
    # 定义函数，实现修改
    def change(self):
        change_name=input("请输入要修改的学生姓名——>")
        for stu in self.stu_list:
            if stu.name==change_name:
                # 提示用户录入新的信息
                stu.gender=input("请输入新的性别：")
                stu.age=int(input("请输入新的年龄："))
                stu.phone=str(input("请输入新的电话："))
                stu.desc=input("请输入新的描述：")
                print(f"学员{stu,change_name}信息修改成功\n")
                break
            else:
                print("查无此人，请重新输入！")
    # 定义函数，实现删除
    def remove(self):
        remove_name=input("请输入你要删除的学生名字——>")
        for stu in self.stu_list:
            if stu.name==remove_name:
                # 从上面封装的stu里面选择对应的名字删除
                self.stu_list.remove(stu)
                print(f"学生{remove_name}信息删除成功\n")
                break
            else:
                print("您要删除的学生信息不在\n")

    # 定义函数，实现查询
    def serach(self):
        serach_name = input("请输入你要查询的学生名字——>")
        for stu in self.stu_list:
            if stu.name == serach_name:
                # 从上面封装的stu里面选择对应的名字查询
                print(stu,end='\n')
                print(f"学生{serach_name}信息查询成功\n")
                break
            else:
                print("您要查询的学生信息不在\n")
    # 定义函数，实现显示
    def load(self):
        # 1.判断列表长度是否为0，如果为0，提示：暂无学生信息
        if len(self.stu_list)==0:
            print("暂无学生信息，请添加后查询!\n")
        # 2.如果不为0，遍历学生列表，打印所有的学生信息
        else:
            for stu in self.stu_list:
                print(stu)
            print('*'*23)
    # 定义函数，实现保存
    def save(self):
        with open('./studentXCMS.txt','w') as f:
            # 将对象列表转化为字典列表
            stu_dict=[stu.__dict__ for stu in self.stu_list]
            #将字典列表转到文件中
            f.write(str(stu_dict)) # 需要转化为字符串
    # 定义函数，实习退出
    def exit(self):
        pass
    # 定义函数，实现上面的所有逻辑
    def start(self):
        # 实现一直循环，否则每次程序都会单独跑一次，并退出
        # 这样就可以一直调用函数，以实现保存功能
        while True:
            input_num=input("请输入您要操作的数字：")
            if input_num=='1':
                print("添加学生信息")
                self.add()
            elif input_num=='2':
                print("修改学生信息")
                self.change()
            elif input_num=='3':
                print("删除学生信息")
                self.remove()
            elif input_num=='4':
                print("查询单个学生信息")
                self.serach()
            elif input_num=='5':
                print("显示所有学生信息")
                print("*"*23)
                self.load()
            elif input_num == '6':
                print("保存所有学生的信息")
                self.save()
            elif input_num=='0':
                result=input("你确定要退出吗？ Y/N-->")
                if result=='Y':
                    print("欢迎下次使用")
                    # 因为有循环，所以有break
                    break
                else:
                    print("输入有误，请重新输入！")

