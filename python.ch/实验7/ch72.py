s = input("请输入字符串：")
t = s.replace(" ","").lower()
if t == t[::-1]:
    print("是回文")
else:
    print("不是回文")