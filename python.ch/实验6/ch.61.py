scores = [int(score) for score in input("请输入若干学生的成绩，空格分隔：").split()]
groups = {"优秀":0, "良好":0, "中等":0, "及格":0, "不及格":0}
for score in scores:
    if score >= 90:
        groups["优秀"] += 1
    elif score >= 80:
        groups["良好"] += 1
    elif score >= 70:
        groups["中等"] += 1
    elif score >= 60:
        groups["及格"] += 1
    else:
        groups["不及格"] += 1
print("成绩分组统计：", groups)