import random
start = 1
end = 100
max_count = 5
secret = random.randint(start, end)
print(f"====猜数游戏====")
print(f"我已经生成一个 {start}~{end} 之间的整数，你最多可以猜 {max_count} 次！")
for cnt in range(1, max_count + 1):
    num = int(input(f"第{cnt}次猜测，请输入数字："))
    if num == secret:
        print("猜对了！游戏结束")
        break
    elif num > secret:
        print("太大了")
    else:
        print("太小了")
else:
    print(f"次数用完，游戏结束！正确答案是：{secret}")