import tkinter as tk

tasks = []

def add_task():
    task = entry.get()
    if  task != "":
        tasks.append(task)
        listbox.insert(tk.END, task)
        entry.delete(0, tk.END)

root = tk.Tk()
root.title("To-Do List")
root.geometry("300x400")

# Input box
entry = tk.Entry(root, width=30)
entry.pack()

# Button
button = tk.Button(root, text ="Add Task", command=add_task)
button.pack()

# List Display
listbox = tk.Listbox(root)
listbox.pack()

root.mainloop()


