f = open("test.txt","r",encoding="utf-8")
lines = f.readlines()
line_count = len(lines)
char_count = 0
word_count = 0
for line in lines:
    char_count += len(line)
    word_count += len(line.split())
print(f"行数：{line_count}，字符数：{char_count}，单词数：{word_count}")
f.close()