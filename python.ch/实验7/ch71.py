s = input("请输入一个字符串：")
length = len(s)
letter = 0
digit = 0
space = 0
other = 0
for ch in s:
    if ch.isalpha():
        letter += 1
    elif ch.isdigit():
        digit += 1
    elif ch.isspace():
        space += 1
    else:
        other += 1
print(f"字符串长度：{length}")
print(f"字母个数：{letter}")
print(f"数字个数：{digit}")
print(f"空格个数：{space}")
print(f"其他字符个数：{other}")