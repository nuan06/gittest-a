def fact_recur(n):
    """递归阶乘，终止条件 n==1"""
    if n == 1:
        return 1
    return n * fact_recur(n - 1)

def hanoi(n, src, mid, dst):
    """汉诺塔递归"""
    if n == 1:
        print(f"移动盘子：{src} → {dst}")
        return
    hanoi(n - 1, src, dst, mid)
    print(f"移动盘子：{src} → {dst}")
    hanoi(n - 1, mid, src, dst)

print("\n=== 任务3测试 ===")
print("递归阶乘 5! =", fact_recur(5))
print("汉诺塔 3 层：")
hanoi(3, "A", "B", "C")