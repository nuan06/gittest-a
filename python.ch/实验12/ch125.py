import csv
file_name = "stu_score.csv"
# 写入
rows = [["name","id","math","eng"],["张三","202601",88,79],["李四","202602",95,90],["王五","202603",66,72]]
with open(file_name,"w",encoding="utf-8",newline="") as f:
    csv.writer(f).writerows(rows)
# 读取、计算平均分
sum_math = 0
count = 0
with open(file_name,"r",encoding="utf-8") as f:
    r = csv.DictReader(f)
    for line in r:
        sum_math += int(line["math"])
        count +=1
print(f"数学平均分：{sum_math/count:.2f}")