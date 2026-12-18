import json

info = {"name":"小明","age":19,"hobby":["读书","打球"]}
# 保存json
with open("info.json","w",encoding="utf-8") as f:
    json.dump(info,f,ensure_ascii=False,indent=2)
# 读取json
with open("info.json","r",encoding="utf-8") as f:
    load_data = json.load(f)
print("读取到的对象：", load_data, type(load_data))