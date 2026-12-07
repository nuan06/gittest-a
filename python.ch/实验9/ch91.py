from functools import reduce

# ========== 任务1：定义函数：最大值、素数判断、阶乘、斐波那契 ==========
def get_max(lst):
    """求列表最大值"""
    max_val = lst[0]
    for i in lst:
        if i > max_val:
            max_val = i
    return max_val

def is_prime(n):
    """判断是否是素数"""
    if n < 2:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True

def factorial_loop(n):
    """循环版阶乘"""
    res = 1
    for i in range(1, n + 1):
        res *= i
    return res

def fib(n):
    """返回前 n 个斐波那契数列"""
    if n <= 0:
        return []
    elif n == 1:
        return [0]
    f = [0, 1]
    for i in range(2, n):
        f.append(f[-1] + f[-2])
    return f

print("=== 任务1测试 ===")
print(get_max([3, 1, 9, 5]))
print(is_prime(17), is_prime(15))
print(factorial_loop(5))
print(fib(8))