# -*- coding: utf-8 -*-
"""
实验八  正则表达式（ch81.py）

任务：
1. 用 re.fullmatch() 校验手机号 / 邮箱 / 身份证号格式（数据：01_待验证清单.csv）
2. 从 02_混合文本.txt 中提取数字、英文单词、日期
3. 用 re.sub() 做敏感词替换、空白压缩（数据：03_违规留言.txt）
4. 用分组提取结构化信息：URL、日志各字段（数据：02、04）
5. 统计文本中符合指定正则模式的字符串数量（数据：04、05）

运行：把本文件和 5 个数据文件放在同一目录，直接 python ch81.py
"""

import re
import os
from collections import Counter

# ============ 0. 通用小工具 ============

def read_text(filename):
    """读取文件，找不到就退回到 data/ 子目录再试一次"""
    for path in (filename, os.path.join('data', filename)):
        if os.path.exists(path):
            with open(path, encoding='utf-8') as f:
                return f.read()
    raise FileNotFoundError(f'找不到文件：{filename}')


def title(text):
    """打印章节标题"""
    print('\n' + '=' * 64)
    print(text)
    print('=' * 64)


def count_matches(pattern, text, flags=0):
    """任务5的核心：统计符合 pattern 的字符串个数，并返回匹配列表"""
    result = re.findall(pattern, text, flags)
    return len(result), result


def pad(s, width):
    """按显示宽度左对齐（中文算 2 个字符宽，否则表格会歪）"""
    s = str(s)
    real = sum(2 if ord(ch) > 127 else 1 for ch in s)
    return s + ' ' * max(0, width - real)


# ============ 1. 格式校验 ============

# 手机号：1 开头，第二位 3-9，后面 9 位数字，共 11 位
# 注意：这里必须写 [0-9] 而不是 \d ！Python3 的 \d 能匹配全角数字'８'
PATTERN_PHONE = r'1[3-9][0-9]{9}'

# 从长文本里“找”手机号，必须加左右边界，否则身份证号里的 11 位数字会被误抓
# 例：110105199803075214 中的 19980307521 会被当成手机号
PATTERN_PHONE_SEARCH = r'(?<![0-9])1[3-9][0-9]{9}(?![0-9])'

# 邮箱：本地部分不能以点开头/结尾、不能有空格和中文；域名至少要有一个点，顶级域名>=2个字母
PATTERN_EMAIL = (
    r'[A-Za-z0-9](?:[A-Za-z0-9._%+-]*[A-Za-z0-9])?'      # 本地部分
    r'@'
    r'[A-Za-z0-9](?:[A-Za-z0-9-]*[A-Za-z0-9])?'          # 域名首段
    r'(?:\.[A-Za-z0-9](?:[A-Za-z0-9-]*[A-Za-z0-9])?)*'   # 中间若干段
    r'\.[A-Za-z]{2,}'                                     # 顶级域名
)

# 身份证号（18位）：6位地区码 + 8位出生日期 + 3位顺序码 + 1位校验位(数字或X)
PATTERN_IDCARD = (
    r'[1-9][0-9]{5}'                                      # 地区码，首位不为0
    r'(?:18|19|20)[0-9]{2}'                                # 年份
    r'(?:0[1-9]|1[0-2])'                                   # 月份 01-12
    r'(?:0[1-9]|[12][0-9]|3[01])'                          # 日期 01-31
    r'[0-9]{3}'                                            # 顺序码
    r'[0-9Xx]'                                             # 校验位
)

RULES = {
    '手机号': PATTERN_PHONE,
    '邮箱': PATTERN_EMAIL,
    '身份证号': PATTERN_IDCARD,
}


def check_format(value, kind):
    """按类型校验，返回 True/False"""
    return re.fullmatch(RULES[kind], value) is not None


def task1():
    title('任务1：验证手机号 / 邮箱 / 身份证号格式')
    text = read_text('01_待验证清单.csv')
    lines = text.strip().splitlines()[1:]        # 跳过表头

    print(pad('序号', 6) + pad('类型', 12) + pad('取值', 34) + '结果')
    print('-' * 68)

    stat = {'手机号': [0, 0], '邮箱': [0, 0], '身份证号': [0, 0]}   # [合法数, 总数]
    for line in lines:
        if not line.strip():
            continue
        no, kind, value = line.split(',', 2)
        ok = check_format(value, kind)
        stat[kind][1] += 1
        if ok:
            stat[kind][0] += 1
        mark = '✓ 合法' if ok else '✗ 不合法'
        print(pad(no, 6) + pad(kind, 12) + pad(value, 34) + mark)

    print('-' * 68)
    for kind, (ok, total) in stat.items():
        print(f'{kind}：{ok}/{total} 条合法')


# ============ 2. 从混合文本中提取 ============

def task2():
    title('任务2：从 02_混合文本.txt 提取数字 / 英文单词 / 日期')
    text = read_text('02_混合文本.txt')

    # ① 数字（含小数）：2024 和 1.2 都要能取到
    nums = re.findall(r'[0-9]+(?:\.[0-9]+)?', text)
    print(f'① 数字共 {len(nums)} 个：')
    print('   ', nums)

    # ② 英文单词（连续字母），去掉纯数字干扰
    words = re.findall(r'[A-Za-z]+', text)
    print(f'\n② 英文单词共 {len(words)} 个：')
    print('   ', words)

    # ③ 日期——严格版：只认 2024-03-05 这种补零的标准写法
    strict = re.findall(r'[0-9]{4}-(?:0[1-9]|1[0-2])-(?:0[1-9]|[12][0-9]|3[01])', text)
    print(f'\n③ 标准日期（严格版）共 {len(strict)} 个：')
    print('   ', strict)

    # ④ 日期——宽松版：用命名分组同时兼容 2024-6-1、2024/4/8、2024年4月8日
    loose_pat = r'(?P<y>[0-9]{4})[-/年](?P<m>[0-9]{1,2})[-/月](?P<d>[0-9]{1,2})日?'
    loose = re.findall(loose_pat, text)
    print(f'\n④ 全部日期（宽松版，命名分组）共 {len(loose)} 个：')
    for y, m, d in loose:
        print(f'   {y}年{int(m):02d}月{int(d):02d}日')

    # ⑤ 反例演示：\d 会吃掉全角数字，而 [0-9] 不会
    s = '123４５6'
    print(f'\n⑤ 陷阱演示：字符串 {s} 中')
    print('   r"\\d+"       ->', re.findall(r'\d+', s), '（把全角也当数字）')
    print('   r"[0-9]+"    ->', re.findall(r'[0-9]+', s), '（只认半角，推荐）')


# ============ 3. re.sub() 替换与压缩 ============

SENSITIVE = r'【广告】|代考|代写|刷单|加微信|免费领取|点击链接|兼职'


def task3():
    title('任务3：用 re.sub() 做敏感词替换与空白压缩')
    text = read_text('03_违规留言.txt')

    # ① 敏感词替换：用函数当替换内容，屏蔽成等长的 *
    masked, n = re.subn(SENSITIVE, lambda m: '*' * len(m.group()), text)
    print(f'① 敏感词替换：共命中 {n} 处')
    for line in masked.splitlines()[:6]:
        print('   ', line)

    # ② 错误示范：\s+ 会把换行也当成空白，全文被压成一行
    flat = re.sub(r'\s+', ' ', text).strip()
    print(f'\n② 错误示范 re.sub(r"\\s+", " ", text)：')
    print(f'   结果只剩 1 行，前 80 字：{flat[:80]}...')

    # ③ 正确做法：只压缩行内空白（半角空格、制表符、全角空格 \u3000），保留换行
    lines = []
    for line in text.splitlines():
        line = re.sub(r'[ \t\u3000]+', ' ', line).strip()
        if line:                      # 丢掉空行
            lines.append(line)
    print(f'\n③ 逐行压缩后共 {len(lines)} 行（原文 {len(text.splitlines())} 行）：')
    for line in lines[:6]:
        print('   ', line)

    # ④ 另一种写法：先把行尾空白去掉，再把连续空行压成一个
    tidy = re.sub(r'[ \t\u3000]+', ' ', masked)
    tidy = re.sub(r'\n\s*\n+', '\n', tidy)
    print(f'\n④ 替换+压缩组合后，非空行数：{len([l for l in tidy.splitlines() if l.strip()])}')


# ============ 4. 分组提取结构化信息 ============

task4_rows_cache = []      # 供任务5复用任务4解析出的日志字段

URL_PAT = r'(?P<scheme>https?)://(?P<host>[^/\s:]+)(?::(?P<port>[0-9]+))?(?P<path>/[^\s]*)?'
LOG_PAT = (
    r'(?P<time>[0-9]{4}-[0-9]{2}-[0-9]{2} [0-9]{2}:[0-9]{2}:[0-9]{2})\s+'
    r'(?P<ip>[0-9]{1,3}(?:\.[0-9]{1,3}){3})\s+'
    r'(?P<method>GET|POST|PUT|DELETE)\s+'
    r'(?P<url>\S+)\s+'
    r'(?P<status>[0-9]{3})\s+'
    r'(?P<cost>[0-9.]+)'
)


def task4():
    title('任务4：用分组提取 URL 与日志结构化信息')

    # ① 从通知里抓 URL，按 协议/主机/端口/路径 拆开
    text = read_text('02_混合文本.txt')
    print('① URL 分组解析：')
    print(f'   {"协议":<8}{"主机":<28}{"端口":<8}{"路径"}')
    for m in re.finditer(URL_PAT, text):
        d = m.groupdict()
        print(f'   {d["scheme"]:<8}{d["host"]:<28}{d["port"] or "-":<8}{d["path"] or "/"}')

    # ② 解析访问日志，每条拆成 6 个字段
    log_text = read_text('04_访问日志.txt')
    print(f'\n② 日志解析（{len(log_text.strip().splitlines())} 行）：')
    print(pad('时间', 22) + pad('IP', 18) + pad('方法', 9) + pad('状态', 7) + '耗时')
    rows = []
    for line in log_text.strip().splitlines():
        m = re.fullmatch(LOG_PAT, line.strip())
        if m:
            d = m.groupdict()
            rows.append(d)
            print(pad(d['time'], 22) + pad(d['ip'], 18) + pad(d['method'], 9)
                  + pad(d['status'], 7) + d['cost'] + 's')
    print(f'   共成功解析 {len(rows)} 条')
    global task4_rows_cache
    task4_rows_cache = rows

    # ③ 用分组把路径里的数字 id 单独抠出来
    ids = re.findall(r'[?&]id=([0-9]+)', log_text)
    print(f'\n③ 路径中 ?id= 的参数值：{ids}')


# ============ 5. 统计符合指定模式的字符串数量 ============

def task5():
    title('任务5：统计文本中符合指定正则模式的字符串数量')

    mixed = read_text('02_混合文本.txt')
    log = read_text('04_访问日志.txt')
    comment = read_text('05_课程评论.txt')

    tasks = [
        ('通知-手机号', PATTERN_PHONE_SEARCH, mixed),
        ('通知-邮箱', PATTERN_EMAIL, mixed),
        ('通知-标准日期', r'[0-9]{4}-(?:0[1-9]|1[0-2])-(?:0[1-9]|[12][0-9]|3[01])', mixed),
        ('通知-URL', r'https?://\S+', mixed),
        ('日志-IP', r'(?<![0-9.])[0-9]{1,3}(?:\.[0-9]{1,3}){3}(?![0-9.])', log),
        ('日志-4xx/5xx 错误', r'(?<=\s)(?:4[0-9]{2}|5[0-9]{2})(?=\s)', log),
        ('评论-话题标签', r'#[^#\n]{1,20}#', comment),
        ('评论-邮箱', PATTERN_EMAIL, comment),
        ('评论-手机号', PATTERN_PHONE_SEARCH, comment),
    ]

    print(pad('统计项', 22) + pad('匹配数', 10) + '示例')
    print('-' * 68)
    for name, pat, src in tasks:
        n, items = count_matches(pat, src)
        sample = '、'.join(str(x) for x in items[:3])
        print(pad(name, 22) + pad(n, 10) + sample)

    # 对照组：不加边界时，身份证号里的数字会被当成手机号
    wrong_n, wrong_items = count_matches(PATTERN_PHONE, comment)
    print(f'\n对照：不加边界 r"1[3-9][0-9]{{9}}" 在评论里抓到 {wrong_n} 个 -> {wrong_items}')
    print('      多出来的 19980307521 来自身份证号 110105199803075214，属于误匹配')

    # IP 访问次数排行榜（用任务4解析出的 ip 字段，避免把 URL 里的 IP 也算进来）
    ips = [r['ip'] for r in task4_rows_cache]
    top = Counter(ips).most_common(3)
    print('\nIP 访问次数 Top3：')
    for ip, c in top:
        print(f'   {pad(ip, 18)}{c} 次')

    # 话题标签出现次数
    _, tags = count_matches(r'#[^#\n]{1,20}#', comment)
    print('\n话题标签统计：')
    for tag, c in Counter(tags).most_common():
        print(f'   {pad(tag, 16)}{c} 次')


def main():
    task1()
    task2()
    task3()
    task4()
    task5()
    print('\n全部任务执行完毕。')


if __name__ == '__main__':
    main()