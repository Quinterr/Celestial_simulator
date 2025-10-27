import tkinter as tk

root = tk.Tk()
root.title("Пустое окно")
root.geometry("400x300")

def on_closing():
    root.destroy()


root.protocol("WM_DELETE_WINDOW", on_closing)
root.mainloop()
