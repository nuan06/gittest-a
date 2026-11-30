s = input("请输入原始字符串：")
sub = input("请输入要查找的子串：")
new_sub = input("请输入替换成的新子串：")
if sub in s:
    idx = s.find(sub)
    print(f"找到子串，起始下标：{idx}")
else:
    print("未找到该子串")
s_replace = s.replace(sub, new_sub)
print("替换后的字符串：", s_replace)
lst = s.split()
print("按空格分割得到列表：", lst)
s_join = '#'.join(lst)
print("用#重新连接：", s_join)