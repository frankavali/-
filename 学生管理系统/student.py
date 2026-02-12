# 1.定义学生类
class student():
    # 该魔法方法，用于初始化 chunchu属性信息
    def __init__(self,name,gender,age,phone,desc):
        self.name=name
        self.gender=gender
        self.age=age
        self.phone=phone
        self.desc=desc
    # 该魔法方法，用于打印学生信息
    def __str__(self):
        return f'姓名：{self.name}，性别:{self.gender}，年龄:{self.age}，电话:{self.phone}，描述:{self.desc}'

if __name__ == '__main__':  # 作用是被调用的时候不会被立即执行
    s=student('qiaofeng','nan','18','12423423','gai bang bang zhu')
    print(s)