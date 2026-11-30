s = input("请输入一段英文文本：")
punctuation = ',.!?;:"\'()'
for p in punctuation:
    s = s.replace(p, "")
word_list = s.lower().split()
word_count = {}
for word in word_list:
    word_count[word] = word_count.get(word, 0) + 1
print("\n====单词统计结果====")
print(f"总单词数：{len(word_list)}")
for w, cnt in word_count.items():
    print(f"{w} : {cnt} 次")