import tkinter as tk

win = tk.Tk()
win.title("grid布局")
win.geometry("300x150")

tk.Label(win, text="第一个：").grid(row=0, column=0)
tk.Entry(win).grid(row=0, column=1)
tk.Label(win, text="第二个：").grid(row=1, column=0)
tk.Entry(win).grid(row=1, column=1)

win.mainloop()