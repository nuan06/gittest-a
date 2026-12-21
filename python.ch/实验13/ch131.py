try:
    a = int(input("输入被除数："))
    b = int(input("输入除数："))
    res = a / b
    f = open("test.txt", "r")
    print(f.read())
except ZeroDivisionError:
    print("异常：除数不能为0")
except ValueError:
    print("异常：输入不是有效数字")
except FileNotFoundError:
    print("异常：文件不存在")