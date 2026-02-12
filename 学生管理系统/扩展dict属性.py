# __dict__属性：可以把对象转成字典形式
# 需求1：把学生对象-->字典形式，属性名做键，属性值做值
from student import student
s1=student('zhu ge liang','nan','18','124234','dedhnewf')
print(s1)
my_dict=s1.__dict__
print(my_dict)
print(type(my_dict))

# 需求2：把学生对象列表-->字典形式列表
s1=student('zhu ge liang','nan','18','124234','dedhnewf')
s2=student('zhu liang','nan','28','14234','ddhnewf')
s3=student('ge liang','nan','38','12434','dedhnwf')
stu_list=[s1,s2,s3]
list=[]
# 这种情况会报错
for stu in stu_list:
    list.append(stu)
print(list)
# 转化为字典列表
list=[stu.__dict__ for stu in list]
print(list)

# 需求3：把字典-->学生对象
my_dict={'name':'ge liang','gender':'nan','age':'38','phone':'12434','desc':'dedhnwf'}
s5=student(my_dict['name'],my_dict['gender'],my_dict['age'],my_dict['phone'],my_dict['desc'])
print(s5)
# 以上的那个方法为复杂方法
# 以下为字典转对象的简单方法
s6=student(**my_dict)
print(s6)
