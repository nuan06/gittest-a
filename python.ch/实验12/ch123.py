with open("test.jpg","rb") as f1, open("copy_test.jpg","wb") as f2:
    f2.write(f1.read())
import os
print("原文件大小：", os.path.getsize("test.jpg"))
print("复制文件大小：", os.path.getsize("copy_test.jpg"))