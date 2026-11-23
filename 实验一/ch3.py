s = input("请输入一个字符串：")
# 建立空字典，key是字符，value是计数
count_dict = {}

for char in s:
    if char in count_dict:
        count_dict[char] += 1
    else:
        count_dict[char] = 1

# 找到次数最多的项
max_char = max(count_dict, key=count_dict.get)
max_count = count_dict[max_char]

print(f"出现次数最多的字符：{max_char}，次数：{max_count}")