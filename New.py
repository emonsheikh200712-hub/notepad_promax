import tkinter as tk
from tkinter import messagebox

class TodoApp:
    def __init__(self, root):
        self.root = root
        self.root.title("To-Do List")
        self.root.geometry("400x450")
        self.root.config(bg="#f0f0f0")

        title_label = tk.Label(
            root, text="Emon's list", font=("Arial", 18, "bold"), bg="#6219d0", fg="#FFF9F9"
        )
        title_label.pack(pady=15)
        title= self.root.title("Emon's list")

        input_frame = tk.Frame(root, bg="#6219d0")
        input_frame.pack(pady=5)

        self.task_entry = tk.Entry(
            input_frame, font=("Arial", 14), width=20, bd=2, relief="solid"
        )
        self.task_entry.pack(side=tk.LEFT, padx=5)
        self.task_entry.bind("<Return>", lambda event: self.add_task())

        add_button = tk.Button(
            input_frame, text="Add Task", font=("Arial", 11, "bold"),
            bg="#4CAF50", fg="white", padx=10, pady=2, command=self.add_task
        )
        add_button.pack(side=tk.LEFT, padx=5)

        list_frame = tk.Frame(root, bg="#6219d0")
        list_frame.pack(pady=15)

        self.task_listbox = tk.Listbox(
            list_frame, font=("Arial", 12), width=32, fg="#045316", height=12,
            bd=2, relief="solid", selectbackground="#a6a6a6"
        )
        self.task_listbox.pack(side=tk.LEFT, fill=tk.BOTH)

        scrollbar = tk.Scrollbar(list_frame, orient=tk.VERTICAL, command=self.task_listbox.yview)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        self.task_listbox.config(yscrollcommand=scrollbar.set)

       
        action_frame = tk.Frame(root, bg="#f0f0f0")
        action_frame.pack(pady=5)

        delete_button = tk.Button(
            action_frame, text="Delete Task", font=("Arial", 10, "bold"),
            bg="#f44336", fg="white", width=12, pady=5, command=self.delete_task
        )
        delete_button.pack(side=tk.LEFT, padx=10)

        clear_button = tk.Button(
            action_frame, text="Clear All", font=("Arial", 10, "bold"),
            bg="#ff9800", fg="white", width=12, pady=5, command=self.clear_all
        )
        clear_button.pack(side=tk.LEFT, padx=10)

    def add_task(self):
        task = self.task_entry.get().strip()
        if task != "":
            self.task_listbox.insert(tk.END, task)
            self.task_entry.delete(0, tk.END)
        else:
            messagebox.showwarning("Warning", "You must enter a task.")

    def delete_task(self):
        try:
            selected_index = self.task_listbox.curselection()[0]
            self.task_listbox.delete(selected_index)
        except IndexError:
          messagebox.showwarning("Warning", "You must select a task to delete.")

    def clear_all(self):
        if self.task_listbox.size() > 0:
            if messagebox.askyesno("Confirmation", "Are you sure you want to clear all tasks?"):
                self.task_listbox.delete(0, tk.END)
        else:
            messagebox.showinfo("Info", "The list is already empty.")

if __name__ == "__main__":
    root = tk.Tk()
    app = TodoApp(root)
    root.config(bg="#6219d0")
    root.mainloop()