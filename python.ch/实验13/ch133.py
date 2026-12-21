def check_age(age):
    assert age >= 0, "年龄不能为负数"
    print(f"年龄：{age}")

check_age(18)
#check_age(-5)  # 触发断言错误