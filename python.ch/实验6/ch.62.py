print("1-10000的水仙花数有：")
shu = 9
for i in range(10, 1000):
    a = i // 100
    b = i % 100 // 10
    c = i % 10
    if a**3 + b**3 + c**3 == i:
        print(i)
        shu += 1
for i in range(1000, 10001):
    a = i // 1000
    b = i % 1000 // 100
    c = i % 100 // 10
    d = i % 10
    if a**4 + b**4 + c**4 + d**4 == i:
        print(i)
        shu += 1
print("水仙花数的个数为：", shu)