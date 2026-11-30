import random
num = random.randint(1,100)
cishu = 0
flag = True
# print(num)
while flag :
    caishu = int(input("请输入你猜的数字："))
    cishu += 1
    if caishu == num :
        print("猜对了")
        break
    else :
        if caishu > num :
            print("猜大了")
        else:
            print("猜小了")
print(f"你猜了{cishu}次")