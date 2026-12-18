from pathlib import Path
p = Path("./")
cnt = {}
for f in p.iterdir():
    if f.is_file():
        suf = f.suffix
        cnt[suf] = cnt.get(suf,0)+1
print("文件后缀分布：", cnt)