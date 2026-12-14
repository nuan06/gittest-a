s = input("请输入要追加的内容：")
f = open("test.txt","a",encoding="utf-8")
f.write("\n"+s)
f.close()
# 读取验证
f = open("test.txt","r",encoding="utf-8")
print(f.read())
f.close()