def log_decorator(func):
    def wrapper(*args, **kwargs):
        print("【函数开始执行】")
        ret = func(*args, **kwargs)
        print("【函数执行结束】")
        return ret
    return wrapper

@log_decorator
def say_hello(name):
    print(f"hello {name}")

print("\n=== 任务5测试 ===")
say_hello("小明")