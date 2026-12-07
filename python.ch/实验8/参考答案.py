# -*- coding: utf-8 -*-
"""实验八 正则表达式 —— 数据集参考答案

用法：
    python 参考答案.py            # 打印 5 个任务的参考输出
    from 参考答案 import task1   # 或在别的脚本里调用单个任务

每个函数只依赖 data/ 下的数据文件，不需要额外安装库。
"""

import re
from collections import Counter
from pathlib import Path

BASE = Path(__file__).resolve().parent
DATA = BASE / "data"


# ---------------------------------------------------------------- 任务 1
# 判定口径（写进实验报告时要说明）：
#   手机号   11 位，以 1 开头、第 2 位 3~9，只认 ASCII 数字
#   邮箱     本地部分不以点开头/结尾、不出现连续点；域名至少一个点；顶级域 >= 2 个字母
#   身份证   18 位；前 17 位数字；末位数字或大写 X；出生日期段月份 01-12、日 01-31、年份 19xx/20xx
MOBILE = re.compile(r"1[3-9]\d{9}", re.ASCII)
EMAIL = re.compile(
    r"[A-Za-z0-9]+(?:[._%+-][A-Za-z0-9]+)*"
    r"@(?:[A-Za-z0-9](?:[A-Za-z0-9-]*[A-Za-z0-9])?\.)+[A-Za-z]{2,}",
    re.ASCII,
)
IDCARD = re.compile(
    r"[1-9]\d{5}(?:19|20)\d{2}(?:0[1-9]|1[0-2])(?:0[1-9]|[12]\d|3[01])\d{3}[0-9X]",
    re.ASCII,
)

PATTERNS = {"手机号": MOBILE, "邮箱": EMAIL, "身份证号": IDCARD}


def task1():
    """逐行校验清单，返回 [(序号, 类型, 取值, 是否合格)]。"""
    import csv

    rows = []
    with open(DATA / "01_待验证清单.csv", encoding="utf-8", newline="") as f:
        for row in csv.DictReader(f):
            value = row["取值"].strip()
            ok = PATTERNS[row["类型"]].fullmatch(value) is not None
            rows.append((int(row["序号"]), row["类型"], row["取值"], ok))
    return rows


# ---------------------------------------------------------------- 任务 2
DATE = re.compile(r"\d{4}-\d{2}-\d{2}", re.ASCII)
NUMBER = re.compile(r"\d+", re.ASCII)
WORD = re.compile(r"[A-Za-z]{2,}", re.ASCII)


def task2():
    """从混合文本里提取数字、日期、邮箱、英文单词。"""
    text = (DATA / "02_混合文本.txt").read_text(encoding="utf-8")
    return {
        "数字": NUMBER.findall(text),
        "日期": DATE.findall(text),
        "邮箱": EMAIL.findall(text),
        "英文单词": WORD.findall(text),
    }


# ---------------------------------------------------------------- 任务 3
SENSITIVE = ["加微信", "免费领取", "代考", "代写", "兼职刷单", "点击链接"]
SENSITIVE_RE = re.compile("|".join(SENSITIVE))
BLANK_RE = re.compile(r"[ \t\u3000]+")
EMPTY_LINE_RE = re.compile(r"^\s*$", re.MULTILINE)


def task3():
    """敏感词替换 + 空白压缩，返回清洗后的文本和统计信息。"""
    raw = (DATA / "03_违规留言.txt").read_text(encoding="utf-8")

    masked, hit = SENSITIVE_RE.subn("***", raw)

    compressed_lines = []
    for line in masked.splitlines():
        line = BLANK_RE.sub(" ", line).strip()
        if line:  # 全是空白的行直接丢掉
            compressed_lines.append(line)

    return {
        "敏感词替换次数": hit,
        "命中分布": Counter(SENSITIVE_RE.findall(raw)),
        "原始行数": len(raw.splitlines()),
        "压缩后行数": len(compressed_lines),
        "压缩后字符数": len("\n".join(compressed_lines)),
        "文本": "\n".join(compressed_lines),
    }


# ---------------------------------------------------------------- 任务 4
LOG_RE = re.compile(
    r"(?P<date>\d{4}-\d{2}-\d{2}) (?P<time>\d{2}:\d{2}:\d{2}) "
    r"(?P<ip>\d{1,3}(?:\.\d{1,3}){3}) "
    r"(?P<method>[A-Z]+) "
    r"(?P<url>\S+) "
    r"(?P<status>\d{3}) "
    r"(?P<cost>\d+\.\d+)"
)
URL_RE = re.compile(
    r"(?P<scheme>https?)://(?P<host>[^/?]+)(?P<path>/[^?\s]*)?(?:\?(?P<query>\S*))?"
)
QUERY_RE = re.compile(r"(?P<key>[A-Za-z_]+)=(?P<value>[^&]+)")


def task4():
    """把访问日志解析成结构化记录。"""
    text = (DATA / "04_访问日志.txt").read_text(encoding="utf-8")
    records = []
    for line in text.splitlines():
        if not line.strip():
            continue
        m = LOG_RE.fullmatch(line.strip())
        if not m:
            continue  # 格式不符的行跳过，便于发现数据问题
        rec = m.groupdict()
        u = URL_RE.fullmatch(rec["url"])
        if u:
            rec.update(u.groupdict())
            rec["query"] = rec.get("query") or ""
            rec["params"] = dict(QUERY_RE.findall(rec["query"]))
        else:
            rec.update({"scheme": None, "host": None, "path": None, "query": "", "params": {}})
        records.append(rec)
    return records


# ---------------------------------------------------------------- 任务 5
TAG_RE = re.compile(r"#([^#\s]{2,10})#")
CJK_RE = re.compile(r"[\u4e00-\u9fa5]+")


def task5():
    """统计评论数据里符合指定模式的字符串数量。"""
    lines = [
        line for line in (DATA / "05_课程评论.txt").read_text(encoding="utf-8").splitlines()
        if line.strip()
    ]
    tags = TAG_RE.findall("\n".join(lines))
    return {
        "评论条数": len(lines),
        "含邮箱的评论": sum(1 for s in lines if EMAIL.search(s)),
        "邮箱出现次数": sum(len(EMAIL.findall(s)) for s in lines),
        "含手机号的评论": sum(1 for s in lines if MOBILE.search(s)),
        "话题标签总数": len(tags),
        "话题标签去重": sorted(set(tags)),
        "提到 Python 的评论": sum(1 for s in lines if re.search("python", s, re.IGNORECASE)),
        "状态码分布(任务4)": dict(Counter(r["status"] for r in task4())),
    }


def main():
    print("=" * 68)
    print("任务 1  格式验证")
    print("=" * 68)
    rows = task1()
    for num, kind, value, ok in rows:
        print(f"{num:>2}  {kind:<4} {value:<22} {'合格' if ok else '不合格'}")
    ok_count = Counter(kind for _, kind, _, ok in rows if ok)
    print("合格数量：", dict(ok_count), " 合计：", sum(ok_count.values()))

    print()
    print("=" * 68)
    print("任务 2  混合文本提取")
    print("=" * 68)
    t2 = task2()
    for key, items in t2.items():
        print(f"{key}（{len(items)} 个）：{items}")

    print()
    print("=" * 68)
    print("任务 3  敏感词替换 + 空白压缩")
    print("=" * 68)
    t3 = task3()
    for key in ("敏感词替换次数", "命中分布", "原始行数", "压缩后行数", "压缩后字符数"):
        print(f"{key}：{t3[key]}")
    print("--- 清洗结果 ---")
    print(t3["文本"])

    print()
    print("=" * 68)
    print("任务 4  日志分组提取")
    print("=" * 68)
    recs = task4()
    print(f"解析成功 {len(recs)} / 总行数 "
          f"{len((DATA / '04_访问日志.txt').read_text(encoding='utf-8').splitlines())}")
    print("主机分布：", dict(Counter(r["host"] for r in recs)))
    print("状态码分布：", dict(Counter(r["status"] for r in recs)))
    print("带 id 参数的请求：",
          [r["params"]["id"] for r in recs if "id" in r["params"]])
    print("按日期分组：", dict(Counter(r["date"] for r in recs)))

    print()
    print("=" * 68)
    print("任务 5  模式统计")
    print("=" * 68)
    for key, value in task5().items():
        print(f"{key}：{value}")


if __name__ == "__main__":
    main()
