import tkinter as tk

def add():
    try:
        a = float(e1.get())
        b = float(e2.get())
        res = a + b
        lab_res.config(text=f"结果：{res}")
    except ValueError:
        lab_res.config(text="输入错误！")

win = tk.Tk()
win.title("加法计算器")

tk.Label(win, text="数字1：").grid(row=0, column=0)
e1 = tk.Entry(win)
e1.grid(row=0, column=1)
tk.Label(win, text="数字2：").grid(row=1, column=0)
e2 = tk.Entry(win)
e2.grid(row=1, column=1)
tk.Button(win, text="相加", command=add).grid(row=2, column=0, columnspan=2)
lab_res = tk.Label(win, text="")
lab_res.grid(row=3, column=0, columnspan=2)

win.mainloop()