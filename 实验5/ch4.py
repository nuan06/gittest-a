s = input("请输入字符串：")
freq = {}

for c in s:
    # 判断是否是字母或者数字
    if c.isalnum():
        if c in freq:
            freq[c] += 1
        else:
            freq[c] = 1

print(freq)