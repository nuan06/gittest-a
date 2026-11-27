from functools import reduce
# 输入处理：每行一个集合，这里示例输入方式，也可以自己改
# 示例输入：{1,2,3} {3,4,5} {5,6,7}
data = input("请输入多个集合，用空格隔开：").split()
# 字符串转集合
list_of_sets = [eval(s) for s in data]
# reduce + lambda 求并集
res = reduce(lambda a, b: a | b, list_of_sets)
print("并集：", res)