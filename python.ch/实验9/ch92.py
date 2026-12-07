def func_args(a, b=10, *args, **kwargs):
    print(f"a = {a}, 默认参数 b = {b}")
    print("可变位置参数 *args：", args)
    print("可变关键字参数 **kwargs：", kwargs)

print("\n=== 任务2测试 ===")
func_args(1, 2, 3, 4, name="tom", age=18)
func_args(10, name="lily")  # 关键字传参