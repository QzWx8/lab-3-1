from tkinter import *

tk = Tk()
tk.resizable(False, False)
tk.title("Лабораторная работа 3.1")

def change(evt):
    global numbers
    ind = evt.x // 100
    numbers[ind] = 1 if numbers[ind] == 0 else 0
    canvas.itemconfig(buttons[ind], fill='white' if numbers[ind] == 0 else 'black')
    print(numbers)
    canvas.itemconfig(res, text=int(''.join(map(str, numbers)), 2))

numbers = [0] * 8
canvas = Canvas(tk, width=800, height=200, bg='grey22')
buttons = [canvas.create_oval(10 + x, 10, 90 + x, 90, fill='white') for x in range(0, 800, 100)]
res = canvas.create_text(150, 150, text='0', font=('Courir', 32), fill='yellow')
canvas.pack()
canvas.bind_all("<Button-1>", change)

tk.mainloop()
