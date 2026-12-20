import json
import tkinter as tk
from tkinter import messagebox
from pathlib import Path

FILE = Path("tasks.json")


def load_tasks():
    if FILE.exists():
        return json.loads(FILE.read_text())
    return []


def save_tasks(tasks):
    FILE.write_text(json.dumps(tasks, indent=2))


class TodoApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Smart To-Do App")
        self.root.geometry("420x480")

        self.tasks = load_tasks()
        self.visible = []  # task positions currently shown in the list
        self.filter = tk.StringVar(value="all")

        # Add task row
        top = tk.Frame(root)
        top.pack(fill="x", padx=10, pady=10)
        self.entry = tk.Entry(top, font=("Arial", 12))
        self.entry.pack(side="left", fill="x", expand=True)
        self.entry.bind("<Return>", lambda e: self.add_task())
        tk.Button(top, text="Add", command=self.add_task).pack(
            side="left", padx=(8, 0)
        )

        # Filter buttons
        bar = tk.Frame(root)
        bar.pack(fill="x", padx=10)
        for text, value in [
            ("All", "all"),
            ("Pending", "pending"),
            ("Completed", "done"),
        ]:
            tk.Radiobutton(
                bar,
                text=text,
                value=value,
                variable=self.filter,
                command=self.refresh,
            ).pack(side="left", padx=4)

        # Task list
        self.listbox = tk.Listbox(root, font=("Arial", 12), activestyle="none")
        self.listbox.pack(fill="both", expand=True, padx=10, pady=10)

        # Action buttons
        bottom = tk.Frame(root)
        bottom.pack(fill="x", padx=10, pady=(0, 10))
        tk.Button(
            bottom, text="Mark completed", command=self.complete_task
        ).pack(side="left")
        tk.Button(bottom, text="Delete", command=self.delete_task).pack(
            side="left", padx=8
        )

        self.status = tk.Label(root, text="", anchor="w")
        self.status.pack(fill="x", padx=10, pady=(0, 8))

        self.refresh()

    def refresh(self):
        self.listbox.delete(0, tk.END)
        self.visible = []
        mode = self.filter.get()
        for i, t in enumerate(self.tasks):
            if mode == "pending" and t["done"]:
                continue
            if mode == "done" and not t["done"]:
                continue
            mark = "[x]" if t["done"] else "[ ]"
            self.listbox.insert(tk.END, f"{mark} {t['title']}")
            self.visible.append(i)
        done = sum(1 for t in self.tasks if t["done"])
        self.status.config(text=f"{done} of {len(self.tasks)} tasks completed")

    def selected_index(self):
        sel = self.listbox.curselection()
        if not sel:
            messagebox.showinfo("Select a task", "Please click a task first.")
            return None
        return self.visible[sel[0]]

    def add_task(self):
        title = self.entry.get().strip()
        if not title:
            return
        self.tasks.append({"title": title, "done": False})
        save_tasks(self.tasks)
        self.entry.delete(0, tk.END)
        self.refresh()

    def complete_task(self):
        i = self.selected_index()
        if i is not None:
            self.tasks[i]["done"] = True
            save_tasks(self.tasks)
            self.refresh()

    def delete_task(self):
        i = self.selected_index()
        if i is not None:
            self.tasks.pop(i)
            save_tasks(self.tasks)
            self.refresh()


if __name__ == "__main__":
    root = tk.Tk()
    TodoApp(root)
    root.mainloop()
