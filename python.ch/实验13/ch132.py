class MyError(Exception):
    pass

try:
    num = int(input("输入数字："))
    if num < 0:
        raise MyError("负数不允许")
except MyError as e:
    print("自定义异常：", e)
else:
    print("没有异常，数字合法")
finally:
    print("finally 总会执行")