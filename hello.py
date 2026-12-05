import tkinter as tk

root = tk.Tk()
root.title("my first application")
root.geometry("800x500")

hello_label = tk.Label(root, text="Hello World", font=("arial", 20))
hello_label.pack(pady=50)

def say_hello():
    hello_label.config(text="welcome to employee management!")

hello_button = tk.Button(root, text="click me", command=say_hello)
hello_button.pack()


root.mainloop()

