# with读写示例
with open("test.txt","r",encoding="utf-8") as f:
    print(f.read())
# with会自动关闭文件，无需手动close()