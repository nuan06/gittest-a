import tkinter as tk

def show_msg():
    text = entry.get()
    lab_res.config(text=f"你输入的是：{text}")

win = tk.Tk()
win.title("读取输入")
win.geometry("320x180")

entry = tk.Entry(win)
entry.pack()
btn = tk.Button(win, text="点击显示", command=show_msg)
btn.pack()
lab_res = tk.Label(win, text="")
lab_res.pack()

win.mainloop()