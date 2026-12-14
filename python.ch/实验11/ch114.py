# 复制
f1 = open("test.txt","r",encoding="utf-8")
data = f1.read()
f1.close()
f2 = open("copy.txt","w",encoding="utf-8")
f2.write(data)
f2.close()
# 对比
f1 = open("test.txt","r",encoding="utf-8")
f2 = open("copy.txt","r",encoding="utf-8")
if f1.read() == f2.read():
    print("两个文件内容一致")
else:
    print("两个文件内容不一致")
f1.close()
f2.close()