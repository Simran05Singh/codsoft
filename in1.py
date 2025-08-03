import tkinter as tk
from tkinter import messagebox, filedialog

class TodoApp:
    def __init__(self, master):
        self.master = master
        master.title("To-Do List")
        self.tasks = []

        self.entry = tk.Entry(master, width=40)
        self.entry.pack(padx=10, pady=5)

        btn_frame = tk.Frame(master)
        btn_frame.pack(pady=5)

        tk.Button(btn_frame, text="Add", width=10, command=self.add_task).grid(row=0, column=0)
        tk.Button(btn_frame, text="Delete", width=10, command=self.delete_task).grid(row=0, column=1)
        tk.Button(btn_frame, text="Save", width=10, command=self.save_tasks).grid(row=0, column=2)
        tk.Button(btn_frame, text="Load", width=10, command=self.load_tasks).grid(row=0, column=3)

        self.listbox = tk.Listbox(master, width=50, height=12)
        self.listbox.pack(padx=10, pady=5)

    def add_task(self):
        task = self.entry.get().strip()
        if task:
            self.tasks.append(task)
            self.entry.delete(0, tk.END)
            self.update_listbox()
        else:
            messagebox.showwarning("Input needed", "Please enter a task.")

    def delete_task(self):
        sel = self.listbox.curselection()
        if sel:
            self.tasks.pop(sel[0])
            self.update_listbox()
        else:
            messagebox.showwarning("Selection needed", "Please select a task to delete.")

    def update_listbox(self):
        self.listbox.delete(0, tk.END)
        for t in self.tasks:
            self.listbox.insert(tk.END, t)

    def save_tasks(self):
        filepath = filedialog.asksaveasfilename(defaultextension=".txt",
                                                filetypes=[("Text files", "*.txt")])
        if filepath:
            try:
                with open(filepath, "w") as f:
                    for t in self.tasks:
                        f.write(t + "\n")
                messagebox.showinfo("Success", f"Tasks saved to:\n{filepath}")
            except Exception as e:
                messagebox.showerror("Error", f"Could not save file:\n{e}")

    def load_tasks(self):
        filepath = filedialog.askopenfilename(filetypes=[("Text files", "*.txt")])
        if filepath:
            try:
                with open(filepath, "r") as f:
                    self.tasks = [line.strip() for line in f if line.strip()]
                self.update_listbox()
            except Exception as e:
                messagebox.showerror("Error", f"Could not load file:\n{e}")

if __name__ == "__main__":
    root = tk.Tk()
    app = TodoApp(root)
    root.mainloop()
