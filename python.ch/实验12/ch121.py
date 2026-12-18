import csv

# 写入csv
data = [["姓名","学号","分数"],["张三","202601",85],["李四","202602",92],["王五","202603",76]]
with open("score.csv","w",encoding="utf-8",newline="") as f:
    writer = csv.writer(f)
    writer.writerows(data)

# 读取+筛选80分以上
with open("score.csv","r",encoding="utf-8") as f:
    reader = csv.DictReader(f)
    res = [row for row in reader if int(row["分数"])>=80]
print("80分以上记录：", res)