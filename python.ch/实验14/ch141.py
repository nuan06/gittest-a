import tkinter as tk

win = tk.Tk()
win.title("GUI基础实验")
win.geometry("300x200")

lab = tk.Label(win, text="请输入内容：")
lab.pack()

entry = tk.Entry(win)
entry.pack()

btn = tk.Button(win, text="确定")
btn.pack()

win.mainloop()